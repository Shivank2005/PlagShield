# PlagShield — Multi-Language Code Plagiarism Detection System

An AI-powered multi-language code plagiarism detection and visualization platform that combines token-based similarity analysis, AST structural comparison, semantic embeddings, and interactive visual analytics to identify copied, modified, or obfuscated source code submissions.

---

## About The Project

**PlagShield** is an intelligent plagiarism detection platform designed to detect source code similarity across multiple programming languages using both traditional and AI-powered approaches.

Traditional plagiarism detection systems primarily rely on token matching techniques and often fail against advanced obfuscation strategies such as:

- Variable renaming
- Code restructuring
- Loop and control-flow transformations
- Cross-language translation
- Semantic modifications

PlagShield addresses these limitations by integrating:

- **JPlag** token-based similarity analysis
- **AST (Abstract Syntax Tree)** structural comparison
- Cross-language normalization
- **CodeBERT** semantic embeddings
- Machine learning-based plagiarism risk scoring
- Interactive visualization dashboards

The platform supports multiple programming languages including:

- Java
- Python
- C/C++
- JavaScript

PlagShield is designed for:

- Academic institutions
- Competitive programming platforms
- Technical assessment systems
- Software quality analysis
- Research environments

---

# Features

- Multi-language plagiarism detection
- Token-based similarity analysis
- AST-based structural comparison
- Cross-language code normalization
- AI semantic similarity detection using CodeBERT
- Machine learning-based risk scoring
- Anomaly and collusion detection
- Interactive visualization dashboard
- Similarity heatmaps and network graphs
- Side-by-side code diff viewer
- Exportable PDF and CSV reports
- Batch processing support
- Modular multi-service architecture


---

# System Architecture

```text
Input Code Files
        ↓
Preprocessing Module
        ↓
Token-Based Analysis (JPlag)
        ↓
AST Structural Analysis
        ↓
Cross-Language Normalization
        ↓
AI Semantic Embeddings (CodeBERT)
        ↓
ML Risk Classification
        ↓
Clustering & Anomaly Detection
        ↓
Visualization Dashboard & Reports
```

---

# Modules

## 1. Input Module
Handles batch upload and language identification of source code submissions.

## 2. Preprocessing Module
Performs:
- Comment removal
- Whitespace normalization
- Identifier anonymization
- Constant normalization

## 3. Token Similarity Module
Uses JPlag’s Greedy String Tiling (GST) algorithm for token-based similarity detection.

## 4. AST Structural Analysis Module
Analyzes Abstract Syntax Trees to detect structural similarities and obfuscation techniques.

## 5. Cross-Language Normalization Module
Maps language-specific constructs into a unified intermediate representation.

## 6. AI Embedding Module
Uses CodeBERT embeddings for semantic similarity analysis between code fragments.

## 7. ML Classifier & Risk Scoring Module
Combines all similarity features into a unified plagiarism risk score.

## 8. Clustering Module
Detects collusion groups and suspicious submission clusters.

## 9. Visualization Dashboard
Provides:
- Similarity heatmaps
- Network graphs
- Risk-ranked tables
- Code diff viewers

## 10. Report Generation Module
Generates:
- PDF reports
- CSV exports
- Statistical summaries

---

# Tech Stack

## Frontend
- React 19 & Vite
- Tailwind CSS
- `react-force-graph-2d` (D3 force-directed similarity graphs)
- Recharts & `react-diff-viewer-continued`
- jsPDF / html2pdf.js (PDF report export)

## Backend API
- Java 17
- Spring Boot 3.2.4
- Spring Security (Stateless JWT + BCrypt)
- Spring WebSocket (STOMP / SockJS)

## AI & Machine Learning Service
- Python 3.10+ & FastAPI (Uvicorn)
- CodeBERT (`microsoft/codebert-base` via `sentence-transformers`)
- Scikit-learn (`RandomForestClassifier` & `IsolationForest` via `joblib`)
- Groq SDK (optional LLM cross-language translation explanations)

## Database & Storage
- MongoDB (Local or MongoDB Atlas via Spring Data MongoDB)
- Local batch submission storage (`backend/storage/`)

## Tools & Frameworks
- Greedy String Tiling (JPlag-style token analysis)
- Maven 3.9+ & Git / GitHub

---
# Installation

> For detailed environment variables, MongoDB Atlas setup, and troubleshooting, see [Instruction.txt](Instruction.txt).

## Prerequisites

Make sure the following tools are installed on your system:

- Git
- Java 17 (JDK)
- Apache Maven 3.9+
- Python 3.10 or newer
- Node.js 20 or newer (npm included)
- MongoDB (Local Server on port `27017` or MongoDB Atlas)

---

## 1. Clone the Repository

```bash
git clone https://github.com/Shivank2005/PlagShield.git
cd PlagShield
```

---

## 2. Create and Activate a Python Virtual Environment

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### If PowerShell Blocks Activation

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

---

## 3. Install Python Dependencies

```bash
pip install -r codebert-service/requirements.txt
```

---

## 4. Install Frontend Dependencies

```bash
cd frontend
npm install
cd ..
```

---

## 5. Start the Full Application Stack

```powershell
.\start-all.ps1
```

This starts:

- CodeBERT / ML Service → Port `8090`
- Spring Boot Backend API → Port `8082`
- React Frontend → Port `5173`

Open in browser:

```text
http://localhost:5173/
```

---

# Manual Start (Alternative)

If you prefer running services separately:

## Terminal 1 — CodeBERT / ML Service

```bash
cd codebert-service
python app.py
```

---

## Terminal 2 — Spring Boot Backend API

```bash
cd backend
mvn -DskipTests spring-boot:run
```

---

## Terminal 3 — React Frontend

```bash
cd frontend
npm run dev
```

---

# Quick Health Checks

## Frontend

```text
http://localhost:5173/
```

## Backend API

```text
http://localhost:8082/api/analysis/history
```

## CodeBERT / ML Service

```text
http://localhost:8090/health
```
---

# Usage

1. Upload source code submissions
2. Select supported programming languages
3. Run plagiarism analysis
4. View similarity scores and visual reports
5. Export plagiarism reports

---

# Visualization Features

The dashboard includes:

- Similarity Heatmaps
- Submission Network Graphs
- Risk-Ranked Submission Lists
- Cluster Visualization
- Side-by-Side Code Diff Viewer

---

---

# Contributors

- Shivank

---

# License

This project is developed for academic and research purposes.

---

# References

- JPlag
- CodeBERT
- GraphCodeBERT
- CodeXGLUE
- AST-based clone detection research papers

---
