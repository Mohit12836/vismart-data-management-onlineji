# 06 — Core Data Model
Logical model; final SQL migrations and indexes are decided during implementation.

## Entities
- User: UUID, display name, normalized unique email, status, timestamps.
- Role / Permission / RolePermission / UserRole: configurable roles, stable permission keys and scoped assignments.
- Category: key, name, description, status, owner, current schema and retention policy.
- SchemaVersion: category, version, validated schema definition, status, creator/approver and publish date.
- FieldDefinition: schema version, key, label, type, required/default, validation, options, visibility and order.
- Record: UUID, public reference, category, title, status, verification state, validated data, creator/updater and timestamps, archive/delete markers.
- RecordRelation: source/target, relation type, metadata, creator and timestamp.
- SourceReference: linked entity, source type/URI/title/publisher, access/publish dates and evidence note.
- Document / DocumentVersion: file ID, storage key, MIME, size, SHA-256, classification, processing state, uploader and version.
- KnowledgeItem: title/body/category/tags/status/owner/version/sources/review date.
- Skill: name/slug/purpose/triggers/input-output schemas/procedure/constraints/examples/tests/status/version/owner.
- PromptTemplate: name/purpose/body/variable schema/examples/constraints/status/version.
- SOP: title/purpose/steps/checklist/related skills and knowledge/status/version.
- ToolReference: name/capabilities/scopes/connection type/secret reference/limits/cost/status.
- EvaluationCase: resource/version/input/expected result/rubric/pass criteria/result.
- Verification: entity, claims, evidence, reviewer, decision, reason and dates.
- AuditEvent: actor/action/entity/time/request ID/reason/safe before-after summary; append-only.
- ImportJob/ImportRow: mapping, options, totals, row outcomes and errors.
- BackupRun: type, status, time, storage reference, checksum, size and restore test.

## Modeling rules
UUID internal IDs; normalized identity/governance; JSONB only for validated configurable fields; UTC timestamps; human reference separate from UUID; foreign keys; provenance for imported/AI-derived facts; classification for sensitive fields; no plaintext credentials in records.
