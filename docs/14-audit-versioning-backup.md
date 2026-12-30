# 14 — Audit, Versioning, Backup and Recovery
## Audit events
Capture authentication, record changes, archive/restore/delete, schema/category edits, verification/approval, permission/policy changes, imports/exports, file operations, secret-reference changes, backups/restores and AI suggestions/approvals.
Event fields: ID, actor, action, entity, entity ID, time, request ID, reason, outcome and safe before/after summary. Append-only; no ordinary edit/delete UI; restricted viewer; protect from application tampering; define retention.

## Record versions
Version meaningful changes with author, time, reason and changed fields. Provide diff. Restore creates a new version. Retain schema version used to interpret historical data.

## Backup
Cover database, object files/metadata, configuration/schema, audit and secret-manager recovery. Use schedule, encryption, separate credentials/location, retention, checksums, failure alerts and restricted restore authority. Search indexes may be rebuilt.

## RPO/RTO
Owner approves Recovery Point Objective (maximum data-loss window) and Recovery Time Objective (maximum recovery duration); do not invent targets.

## Restore drill
Verify checksum → restore DB/files to isolated target → compare counts/checksums → smoke test → verify permissions/audit → measure recovery time/data-loss window → document result and corrective action. Backup is not proven until restore succeeds.
