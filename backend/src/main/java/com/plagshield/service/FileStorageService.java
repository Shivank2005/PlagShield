package com.plagshield.service;

import org.apache.commons.io.FileUtils;
import org.apache.commons.io.FilenameUtils;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.stereotype.Service;
import org.springframework.web.multipart.MultipartFile;

import java.io.*;
import java.nio.file.*;
import java.util.List;
import java.util.UUID;
import java.util.zip.ZipEntry;
import java.util.zip.ZipInputStream;

@Service
public class FileStorageService {

    private final Path root;

    public FileStorageService(@Value("${file.upload-dir:storage}") String uploadDir) {
        this.root = Paths.get(uploadDir).toAbsolutePath().normalize();
        try {
            Files.createDirectories(root);
        } catch (IOException e) {
            throw new RuntimeException("Could not initialize storage folder", e);
        }
    }

    public Path getRoot() {
        return root;
    }

    /**
     * Deletes a batch's upload folder from disk. Only folders inside the
     * storage root are deleted, so a bad storagePath can never remove
     * anything else on the machine.
     */
    public boolean deleteBatchFolder(String storagePath) {
        if (storagePath == null || storagePath.isBlank()) {
            return false;
        }
        Path batchPath = Paths.get(storagePath).toAbsolutePath().normalize();
        if (!batchPath.startsWith(root) || batchPath.equals(root)) {
            return false;
        }
        try {
            if (Files.exists(batchPath)) {
                FileUtils.deleteDirectory(batchPath.toFile());
            }
            return true;
        } catch (IOException e) {
            System.err.println("Could not delete batch folder " + batchPath + ": " + e.getMessage());
            return false;
        }
    }

    public String storeSubmissions(MultipartFile file, String batchId) {
        return storeSubmissions(List.of(file), batchId);
    }

    public String storeSubmissions(List<MultipartFile> files, String batchId) {
        try {
            Path batchPath = this.root.resolve(batchId);
            Files.createDirectories(batchPath);

            for (MultipartFile file : files) {
                if (file == null || file.isEmpty()) {
                    continue;
                }

                String extension = FilenameUtils.getExtension(file.getOriginalFilename());
                if ("zip".equalsIgnoreCase(extension)) {
                    extractZip(file.getInputStream(), batchPath);
                } else {
                    Path targetFile = batchPath.resolve(file.getOriginalFilename());
                    Files.createDirectories(targetFile.getParent());
                    Files.copy(file.getInputStream(), targetFile, StandardCopyOption.REPLACE_EXISTING);
                }
            }
            return batchPath.toString();
        } catch (Exception e) {
            throw new RuntimeException("Could not store the file. Error: " + e.getMessage());
        }
    }

    private void extractZip(InputStream is, Path targetDir) throws IOException {
        try (ZipInputStream zis = new ZipInputStream(is)) {
            ZipEntry zipEntry = zis.getNextEntry();
            while (zipEntry != null) {
                Path newPath = zipFileHandler(targetDir, zipEntry);
                if (zipEntry.isDirectory()) {
                    Files.createDirectories(newPath);
                } else {
                    Files.createDirectories(newPath.getParent());
                    Files.copy(zis, newPath, StandardCopyOption.REPLACE_EXISTING);
                }
                zipEntry = zis.getNextEntry();
            }
            zis.closeEntry();
        }
    }

    private Path zipFileHandler(Path targetDir, ZipEntry zipEntry) throws IOException {
        Path targetDirResolved = targetDir.resolve(zipEntry.getName());
        Path normalizePath = targetDirResolved.normalize();
        if (!normalizePath.startsWith(targetDir)) {
            throw new IOException("Bad zip entry: " + zipEntry.getName());
        }
        return normalizePath;
    }
}
