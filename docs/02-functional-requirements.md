# 02 — Functional Requirements
Priority: P0 initial release; P1 next; P2 later.

## Identity
- FR-001 P0: secure sign-in/out and authenticated actor identity.
- FR-002 P0: owner/admin can invite, suspend, reactivate and revoke users.
- FR-003 P1: session expiry/revocation and workspace settings.

## Categories and schemas
- FR-010 P0: create, edit, disable and order categories.
- FR-011 P0: category-specific schema and dynamic form.
- FR-012 P0: text, long text, integer, decimal, boolean, date, datetime, URL, email, phone, select, multi-select, relation and file-reference field types.
- FR-013 P0: field label/key/help, required/default, validation, options and visibility.
- FR-014 P1: schema versioning, preview, migration impact and safe publish.

## Records
- FR-020 P0: authorized create/view/edit.
- FR-021 P0: immutable UUID, human reference, category and status.
- FR-022 P0: tags, notes, source references and attachments.
- FR-023 P0: record relationships.
- FR-024 P0: creator/updater/time and history.
- FR-025 P1: archive, soft-delete and restore.
- FR-026 P1: preview and authorization for bulk changes.

## Knowledge and AI resources
- FR-030 P0: knowledge articles with sources, tags, owner, status and version.
- FR-031 P0: skill specifications with inputs, outputs, procedure, dependencies, scopes and tests.
- FR-032 P0: prompt templates with variables, constraints, examples and version.
- FR-033 P0: SOP/playbooks linked to skills and knowledge.
- FR-034 P1: tool references without plaintext credentials.
- FR-035 P1: evaluation datasets and expected outcomes.
- FR-036 P0: generated content stays draft until approved.

## Documents and quality
- FR-040 P0: secure upload and file metadata.
- FR-041 P0: checksum, classification, owner, version and record links.
- FR-042 P1: preview, OCR, extraction and indexing.
- FR-050 P0: field validation and required-value checks.
- FR-051 P0: duplicate candidates.
- FR-052 P0: verification status, evidence, reviewer and date.
- FR-053 P1: expiry and review reminders.

## Search, import/export and governance
- FR-060 P0: search IDs, titles, categories, tags and permitted fields.
- FR-061 P1: advanced filters, sorting and saved views.
- FR-062 P1: CSV/XLSX import with mapping and dry run.
- FR-063 P1: controlled CSV/XLSX/JSON export.
- FR-070 P0: granular roles and permissions.
- FR-071 P0: security-relevant audit events.
- FR-072 P1: record diff and restore.
- FR-073 P1: encrypted backup and restore drill.

## Acceptance criteria
Unauthorized export is denied at API level; schema changes cannot silently erase values; failed imports report rejected rows; restore creates a new version; search never leaks restricted snippets; AI suggestions require approval before becoming trusted data.
