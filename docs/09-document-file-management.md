# 09 — Document and File Management
## Purpose and formats
Secure binary storage with searchable metadata, lineage and governed links. Initial allowed formats: `PDF`, `DOCX`, `XLSX`, `CSV`, `TXT`, `MD`, `PNG`, `JPG/JPEG`, `WEBP` (verified by **magic bytes**, never file extension alone). `ZIP` only after explicit security design (zip-bomb/nested-scan rules). Executables, scripts and macro-enabled Office files (`.xlsm`, `.docm`, `.exe`, `.sh`) are blocked by default.

## Metadata
Immutable file ID; `workspace_id`; original/safe internal filename; magic-byte detected MIME; size; SHA-256; private `storage_key` (never exposed); uploader/UTC time; `classification`; `contains_pii`; linked entities via `EntityFileLink`; controlled tags/`Collection`; processing state; `DocumentVersion`; `RetentionPolicy`; `legal_hold_active` flag.

## Automated upload pipeline
Authorize → validate size/magic-byte type → assign safe internal name → malware scan (quarantine on hit/timeout) → write to private object storage → compute & verify SHA-256 → save metadata & audit → async sandboxed OCR/extraction → generate `CitationAnchor` coordinates → flag uncertain OCR as `QualityIssue` → permission-aware indexing (with `acl_epoch`).

## Versioning, extraction and URL snapshots
- New upload creates a new `DocumentVersion`; prior versions remain per retention policy.
- Show uploader, date, SHA-256, size and change note. Restore creates a **new current version** (never overwrites history).
- OCR/extracted text is strictly marked **derived** with `extractor_name`, `extractor_version` and `LineageEdge` linking back to the exact `DocumentVersion`.
- External web `SourceReference` links may capture an immutable `url_snapshot_document_id` (PDF/HTML archive with capture date & SHA-256) to prevent link rot from breaking verification evidence.

## Access, retention and legal hold
- Private by default; explicit file access policy (no accidental inheritance).
- Short-lived signed downloads only; never expose `storage_key` or bucket paths.
- Soft-delete first; permanent deletion requires elevated role, clean `LegalHold` check (`legal_hold_active = false`), and audit entry.
- Replacing, retracting or deleting a `DocumentVersion` automatically flags linked `SourceReference` entries and triggers downstream staleness (`QualityIssue` / `Needs Review`) via `LineageEdge`.

## Automated monitoring & reconciliation
- Track failed uploads/scans/OCR/indexing, queue lag, storage use, download failures and quarantine items.
- **Automated DB↔S3 reconciliation scrubber** runs on schedule to detect: (a) DB metadata pointing to missing object blobs, (b) checksum mismatches, (c) orphan storage objects older than grace period (quarantined, never auto-deleted blindly).
- Exact SHA-256 identifies exact file duplicates; text similarity only suggests candidates.
