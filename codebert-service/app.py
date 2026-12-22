from __future__ import annotations

import difflib
import hashlib
import math
import os
from pathlib import Path
from typing import Any

import numpy as np
from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from groq import Groq
from joblib import load
from pydantic import BaseModel, Field

load_dotenv()

try:
    from sentence_transformers import SentenceTransformer
except Exception:
    SentenceTransformer = None


app = FastAPI(title="CodeBERT Embedding Service", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class Submission(BaseModel):
    id: str
    code: str = Field(default="")


class EmbeddingsRequest(BaseModel):
    submissions: list[Submission]


class DiffRequest(BaseModel):
    leftId: str
    rightId: str
    leftCode: str
    rightCode: str


class DeepScanRequest(BaseModel):
    code1: str
    code2: str
    filename1: str
    filename2: str


class LLMAnalyzeRequest(BaseModel):
    code1: str
    code2: str
    filename1: str
    filename2: str


class MLPredictRequest(BaseModel):
    tokenScore: float
    structuralScore: float
    semanticScore: float
    isCrossLanguage: int = 0
    languagePair: str = "txt-txt"


_model: Any = None


def _load_model() -> Any:
    global _model
    if _model is not None:
        return _model

    if SentenceTransformer is None:
        _model = False
        return _model

    try:
        # CodeBERT model via sentence-transformers adapter
        _model = SentenceTransformer("microsoft/codebert-base")
    except Exception:
        # Fallback mode keeps API available when model download is blocked.
        _model = False
    return _model


def _hashed_embedding(text: str, dims: int = 10000) -> np.ndarray:
    vec = np.zeros(dims, dtype=np.float32)
    if not text:
        return vec

    chars = text.lower()
    if len(chars) < 3:
        chars = chars + " " * (3 - len(chars))

    for i in range(len(chars) - 2):
        trigram = chars[i : i + 3]
        digest = hashlib.blake2b(trigram.encode("utf-8", errors="ignore"), digest_size=8).digest()
        idx = int.from_bytes(digest, byteorder="little") % dims
        vec[idx] += 1.0

    norm = np.linalg.norm(vec)
    if norm > 0:
        vec = vec / norm
    return vec


def _embed_texts(submissions: list[Submission]) -> np.ndarray:
    model = _load_model()
    embeddings_list = []

    for item in submissions:
        text = item.code or ""
        lines = text.splitlines()
        chunks = []
        chunk_size = 50
        
        for i in range(0, max(1, len(lines)), chunk_size):
            chunk = "\n".join(lines[i:i+chunk_size])
            chunks.append(chunk if chunk else " ")

        if model:
            chunk_embs = model.encode(chunks, normalize_embeddings=True)
            doc_emb = np.mean(chunk_embs, axis=0)
            norm = np.linalg.norm(doc_emb)
            if norm > 0:
                doc_emb = doc_emb / norm
            embeddings_list.append(doc_emb)
        else:
            chunk_embs = [_hashed_embedding(c) for c in chunks]
            doc_emb = np.mean(chunk_embs, axis=0)
            norm = np.linalg.norm(doc_emb)
            if norm > 0:
                doc_emb = doc_emb / norm
            embeddings_list.append(doc_emb)

    return np.array(embeddings_list, dtype=np.float32)


@app.get("/health")
def health() -> dict[str, Any]:
    model = _load_model()
    return {
        "status": "ok",
        "engine": "codebert" if model else "hash-fallback",
        "ml_classifier": "ready" if _ml_model is not None else "unavailable",
        "anomaly_detector": "ready" if _iso_model is not None else "unavailable",
    }


# ── Machine Learning Classifier & Anomaly Detector ──
_BASE_DIR = Path(__file__).resolve().parent
_MODEL_PATH = _BASE_DIR / "model.joblib"
_ISO_MODEL_PATH = _BASE_DIR / "isolation_model.joblib"

_ml_model: Any = None
_iso_model: Any = None


def _load_ml_models() -> tuple[Any, Any]:
    global _ml_model, _iso_model
    if _ml_model is not None and _iso_model is not None:
        return _ml_model, _iso_model

    needs_train = not _MODEL_PATH.exists() or not _ISO_MODEL_PATH.exists()

    if not needs_train:
        try:
            _ml_model = load(_MODEL_PATH)
            _iso_model = load(_ISO_MODEL_PATH)
            return _ml_model, _iso_model
        except Exception as exc:
            print(f"Warning: failed to load saved joblib models ({exc}); retraining...")
            needs_train = True

    if needs_train:
        import train_model

        X, y, groups = train_model.build_synthetic_dataset()
        train_model.train_and_save(X, y, groups, str(_MODEL_PATH))
        _ml_model = load(_MODEL_PATH)
        _iso_model = load(_ISO_MODEL_PATH)

    return _ml_model, _iso_model


# Load pre-trained models immediately on startup
_load_ml_models()


@app.post("/api/ml/predict")
def ml_predict(payload: MLPredictRequest) -> dict[str, Any]:
    clf, iso_clf = _load_ml_models()

    X = np.array([[
        payload.tokenScore,
        payload.structuralScore,
        payload.semanticScore,
        payload.isCrossLanguage,
        payload.languagePair,
    ]], dtype=object)

    # Get probability of class 1 (plagiarism)
    prob = float(clf.predict_proba(X)[0][1])

    # Confidence is how far the probability is from 0.5
    confidence = abs(prob - 0.5) * 2.0 * 100.0

    # Convert to percentage
    score = prob * 100.0

    is_anomaly = False
    if iso_clf is not None:
        is_anomaly = bool(iso_clf.predict(X)[0] == -1)

    return {
        "riskScore": round(score, 2),
        "confidence": round(confidence, 2),
        "isAnomaly": is_anomaly,
    }


@app.post("/api/embeddings/similarity-matrix")
def similarity_matrix(payload: EmbeddingsRequest) -> dict[str, Any]:
    submissions = payload.submissions
    if len(submissions) < 2:
        return {
            "students": [s.id for s in submissions],
            "matrix": [[100.0] for _ in submissions],
            "nodes": [],
            "links": [],
        }

    vectors = _embed_texts(submissions)

    # Calculate raw cosine similarity (since embeddings are normalized, dot product = cosine)
    raw_sim = np.matmul(vectors, vectors.T)
    
    # CodeBERT's raw cosine similarities for code occupy a very narrow cone.
    # Empirically observed:
    #   - Unrelated Java: 0.97 - 0.99
    #   - Plagiarized Java: 0.995 - 1.0
    #   - Cross-language plagiarism: 0.98 - 0.985
    # We map [0.95, 1.0] to [0, 100] to spread this discriminative range.
    matrix = np.clip((raw_sim - 0.95) / 0.05 * 100.0, 0.0, 100.0)

    # Force diagonal to 100
    np.fill_diagonal(matrix, 100.0)

    ids = [s.id for s in submissions]
    nodes = []
    links = []

    for i, node_id in enumerate(ids):
        row = matrix[i]
        avg_sim = float((np.sum(row) - 100.0) / max(1, (len(ids) - 1)))
        nodes.append({
            "id": node_id,
            "avgSimilarity": round(avg_sim, 2),
        })

    for i in range(len(ids)):
        for j in range(i + 1, len(ids)):
            score = float(matrix[i][j])
            if score >= 10.0:
                links.append({
                    "source": ids[i],
                    "target": ids[j],
                    "weight": round(score, 2),
                })

    return {
        "students": ids,
        "matrix": np.round(matrix, 2).tolist(),
        "nodes": nodes,
        "links": sorted(links, key=lambda item: item["weight"], reverse=True),
    }


@app.post("/api/embeddings/diff")
def code_diff(payload: DiffRequest) -> dict[str, Any]:
    left_lines = payload.leftCode.splitlines()
    right_lines = payload.rightCode.splitlines()

    def is_junk(line: str) -> bool:
        cleaned = line.strip()
        if not cleaned: return True
        if cleaned in ["{", "}", "};", "();", "return;", "break;", "continue;", "pass"]: return True
        if cleaned.startswith(("import ", "include ", "using ", "package ", "#include", "from ")): return True
        return False

    matcher = difflib.SequenceMatcher(is_junk, left_lines, right_lines)
    rows = []
    left_no = 1
    right_no = 1

    for opcode, i1, i2, j1, j2 in matcher.get_opcodes():
        if opcode == "equal":
            is_all_junk = all(is_junk(left_lines[i]) for i in range(i1, i2))
            for i, j in zip(range(i1, i2), range(j1, j2)):
                rows.append(
                    {
                        "type": "same" if not is_all_junk else "replace",
                        "leftNo": left_no,
                        "rightNo": right_no,
                        "left": left_lines[i],
                        "right": right_lines[j],
                    }
                )
                left_no += 1
                right_no += 1
        elif opcode == "replace":
            left_chunk = left_lines[i1:i2]
            right_chunk = right_lines[j1:j2]
            max_len = max(len(left_chunk), len(right_chunk))
            for idx in range(max_len):
                left_text = left_chunk[idx] if idx < len(left_chunk) else ""
                right_text = right_chunk[idx] if idx < len(right_chunk) else ""
                rows.append(
                    {
                        "type": "replace",
                        "leftNo": left_no if left_text != "" else None,
                        "rightNo": right_no if right_text != "" else None,
                        "left": left_text,
                        "right": right_text,
                    }
                )
                if left_text != "":
                    left_no += 1
                if right_text != "":
                    right_no += 1
        elif opcode == "delete":
            for i in range(i1, i2):
                rows.append(
                    {
                        "type": "delete",
                        "leftNo": left_no,
                        "rightNo": None,
                        "left": left_lines[i],
                        "right": "",
                    }
                )
                left_no += 1
        elif opcode == "insert":
            for j in range(j1, j2):
                rows.append(
                    {
                        "type": "insert",
                        "leftNo": None,
                        "rightNo": right_no,
                        "left": "",
                        "right": right_lines[j],
                    }
                )
                right_no += 1

    changed = sum(1 for row in rows if row["type"] != "same")
    total = max(1, len(rows))
    overlap = round((1.0 - (changed / total)) * 100.0, 2)

    return {
        "leftId": payload.leftId,
        "rightId": payload.rightId,
        "rows": rows,
        "summary": {
            "lineCount": len(rows),
            "changedLines": changed,
            "overlapPercent": max(0.0, overlap),
        },
    }


@app.post("/api/embeddings/deepscan")
def deep_scan(payload: DeepScanRequest) -> dict[str, Any]:
    try:
        submissions = [
            Submission(id="1", code=payload.code1),
            Submission(id="2", code=payload.code2)
        ]
        vectors = _embed_texts(submissions)
        
        sim = float(np.dot(vectors[0], vectors[1]))
        mapped_score = np.clip((sim - 0.95) / 0.05 * 100.0, 0.0, 100.0)
        
        is_plagiarized = mapped_score > 65.0
        
        if is_plagiarized:
            explanation = (
                f"High structural and semantic similarity detected (Score: {mapped_score:.1f}%). "
                "The logic flow and token embeddings strongly overlap, suggesting heavily modified or directly copied code.\n\n"
                "Variable names may have been changed, but the underlying neural embeddings represent the same algorithmic approach."
            )
        else:
            explanation = (
                f"Semantic similarity is within normal thresholds (Score: {mapped_score:.1f}%). "
                "The embedding models do not detect severe structural plagiarism.\n\n"
                "The code pieces appear to solve the problem using distinct logic or standard, expected boilerplate."
            )
            
        return {
            "plagiarized": bool(is_plagiarized),
            "explanation": explanation
        }
    except Exception as e:
        return {
            "error": str(e),
            "plagiarized": False,
            "explanation": ""
        }


@app.post("/api/llm/analyze-translation")
def analyze_translation(payload: LLMAnalyzeRequest) -> dict[str, Any]:
    api_key = os.environ.get("GROQ_API_KEY")
    if not api_key:
        return {"error": "GROQ_API_KEY not configured"}
    
    try:
        client = Groq(api_key=api_key)
        prompt = f"""
Analyze the following two pieces of code for cross-language translation plagiarism.
Identify how the logic and algorithms map between them. Keep it concise but technical (max 3-4 sentences). Focus on structural and logical similarities rather than variable names.

File 1 ({payload.filename1}):
```
{payload.code1[:3000]}
```

File 2 ({payload.filename2}):
```
{payload.code2[:3000]}
```
"""
        completion = client.chat.completions.create(
            model="qwen/qwen3.8-27b",
            messages=[
                {"role": "system", "content": "You are a senior code analyst finding translated plagiarism."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.1,
            max_tokens=250,
        )
        return {"explanation": completion.choices[0].message.content.strip()}
    except Exception as e:
        return {"error": str(e)}


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("app:app", host="0.0.0.0", port=8090, reload=True)
