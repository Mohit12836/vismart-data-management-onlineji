# 14 — Audit, Versioning, Retention, Backup and Recovery
## Audit events (`AuditEvent`)
Capture: authentication/MFA/break-glass, record & resource changes, archive/restore/delete/merge, schema/category edits, verification/approval/auto-invalidation, `QualityWaiver`, permission/policy changes, `RetentionPolicy`/`LegalHold`, `PrivacyRequest` (DSR), imports/exports/revocations, file scans/downloads, secret-reference changes, backups/restores/scrubber runs and AI suggestions/approvals.
- Fields: ID, `workspace_id`, actor type/ID, action, entity type/ID, UTC time, request ID, reason, outcome and `safe_diff_json`.
- **Non-PII allowlist rule:** `safe_diff_json` records only changed field keys, status transitions and safe hashes/lengths — **never raw PII or secret values**. This keeps audit permanently append-only **and** DPDP/GDPR erasure-compliant.
- Append-only, WORM-protected, no ordinary edit/delete UI, restricted viewer.

## Versioning across all governed entities
- Applies uniformly to `RecordVersion`, `DocumentVersion`, `KnowledgeVersion`, `SkillVersion`, `PromptVersion`, `SOPVersion` and `SchemaVersion`.
- Version every **meaningful change** (business fields, links, lifecycle, classification) with author, UTC time, reason, `batch_id` and changed field list.
- Provide side-by-side diff; **restore always creates a new current version** (never overwrites history).
- Retain the exact `SchemaVersion` used for historical record snapshots so old records always render accurately.

## Retention, disposal & legal hold
- **Clock triggers (`RetentionPolicy`):** explicitly defined per policy (`created_at`, `archived_at`, `last_verified_at` or `expiry_date`) — never guessed.
- **Conflict resolution:** if a record or document belongs to multiple policies (e.g., linked across categories), **`longest_wins`** applies automatically unless an approved legal override exists.
- **`LegalHold` override:** an active legal hold freezes archive disposal, permanent delete and DSR erasure for covered entities/versions until formally released by an authorized owner.
- **Pre-disposal review:** automated job lists expiring items 30/7 days ahead via `Notification` before executing `archive`, `anonymize` or `purge`.

## Backup consistency & ransomware protection
- Cover: PostgreSQL database (plus schema/config/seed versions), private object storage files/metadata, audit logs, and secret-manager recovery instructions.
- **DB↔S3 point-in-time consistency:** coordinate backups using a snapshot manifest (`db_lsn_or_snapshot_id` + `storage_manifest_ref` listing exact object versions & SHA-256 checksums) so restored DB rows never point to missing blobs.
- **Immutable (WORM) backups:** store encrypted backups in a separate account/region/location with object lock so compromised admin credentials or ransomware cannot delete/encrypt backups.
- Schedule, retention, checksums, automated failure alerts and restricted restore authority. Search indexes and embeddings are derived and rebuildable.

## RPO / RTO
Owner approves **Recovery Point Objective** (maximum data-loss window) and **Recovery Time Objective** (maximum recovery duration); do not invent targets.

## Restore drill & erasure replay
Backup is **not proven until restore succeeds**:
1. Verify backup manifest checksums and WORM lock status.
2. Restore DB + exact referenced object versions to an **isolated environment**.
3. Re-apply any completed `PrivacyRequest` **erasure tombstones** automatically (prevents resurrected personal data!).
4. Run automated DB↔S3 reconciliation scrubber and compare counts/checksums.
5. Smoke test app, permissions, `AliasRedirect`, `AuditEvent` integrity and `LegalHold` flags.
6. Measure actual recovery duration and data-loss window against approved RPO/RTO.
7. Save result in `BackupRun` with corrective actions.
