# 09 — Document and File Management
## Purpose and formats
Secure binary storage with searchable metadata and governed links. Initial formats: PDF, DOCX, XLSX, CSV, TXT, MD, PNG, JPG/JPEG and WEBP. ZIP only after explicit security design. Executables blocked by default.

## Metadata
Immutable file ID; original/safe filename; detected MIME; size; SHA-256; private storage key; uploader/time; classification; related records; tags/collection; processing state; version; retention/legal hold.

## Upload pipeline
Authorize → validate size/type → safe internal name → malware scan where available → private object storage → checksum → metadata/audit → async OCR/extraction → review uncertain extraction → permission-aware indexing.

## Versioning and extraction
New upload creates new version. Preserve prior versions per policy. Show uploader/date/checksum/size/change note. Restore creates new current version. Sandbox processing; OCR scanned files when enabled; preserve original; store extractor/version/time; mark extracted text as derived.

## Access and retention
Private by default. Explicit file policy; no accidental permission inheritance. Short-lived signed downloads; never expose storage keys. Soft-delete first; legal hold overrides routine deletion; permanent deletion restricted and audited.

## Monitoring
Track failed uploads/scans/OCR/indexing, lag, storage use, orphan objects and download failures. Exact checksum identifies exact duplicates; similarity only suggests candidates.
