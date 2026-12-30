# 02 — Functional Requirements
Priority: `P0` initial MVP release (Phases 1–5); `P1` next (Phases 5–6); `P2` later (Phases 7–8).
Format: `- FR-### | Priority | Status | Requirement`
Allowed statuses: `Proposed`, `Approved`, `In Development`, `Implemented`, `Deferred`, `Deprecated`.

## Identity and Workspaces
- FR-001 | P0 | Proposed | Secure sign-in/out and authenticated actor identity.
- FR-002 | P0 | Proposed | Owner/admin can invite, suspend, reactivate and revoke users.
- FR-003 | P1 | Proposed | Session expiry/revocation and workspace settings.
- FR-004 | P0 | Proposed | `Workspace` isolation (`workspace_id` on all tenant-scoped entities) ready for Row-Level Security even in single-workspace launch.
- FR-005 | P0 | Proposed | MFA for privileged roles and monitored break-glass administrator procedure.

## Categories and Schemas
- FR-010 | P0 | Proposed | Create, edit, disable and order categories with dependency checks before disabling.
- FR-011 | P0 | Proposed | Category-specific schema and dynamic form generation.
- FR-012 | P0 | Proposed | Support all 24 canonical field types listed below (synchronized with `docs/07-categories-and-records.md`).
- FR-013 | P0 | Proposed | Field label/key/help, required/default, validation, options, conditional visibility, sensitivity, PII flag and searchability.
- FR-014 | P1 | Proposed | Schema versioning, preview, publish impact report and safe publish/rollback.
- FR-015 | P1 | Proposed | Safe schema evolution supporting immutable field keys/aliases, lazy vs eager backfill modes, and non-destructive required-field rollout.
- FR-016 | P0 | Proposed | Cross-field and cross-record declarative validation rules (e.g., date ranges, conditional required, currency pairing).
- FR-017 | P2 | Proposed | Multilingual labels, help text and content (`locale`-aware `en-IN`, `hi-IN`, etc.) with fallback language.

### Canonical Field Types (24)
<!-- field-types:start -->
- `text`
- `long_text`
- `integer`
- `decimal`
- `currency`
- `percentage`
- `boolean`
- `date`
- `datetime`
- `duration`
- `email`
- `phone`
- `url`
- `identifier`
- `locale`
- `address`
- `geo`
- `select`
- `multi_select`
- `relation`
- `file_reference`
- `repeatable_group`
- `controlled_json`
- `computed`
<!-- field-types:end -->

## Records, Concurrency and Versioning
- FR-020 | P0 | Proposed | Authorized create/view/edit respecting field-level permissions and classification.
- FR-021 | P0 | Proposed | Immutable internal UUID plus auto-generated human public reference (`<CAT>-<YYYY>-<SEQ>`), category and lifecycle status.
- FR-022 | P0 | Proposed | Controlled tags, notes, field-level source references and attachments.
- FR-023 | P0 | Proposed | Typed `RecordRelation` links with endpoint validation, temporal dates (`valid_from`/`valid_to`) and cycle checks for DAG types.
- FR-024 | P0 | Proposed | Creator/updater/UTC timestamp, meaningful-change definition and history.
- FR-025 | P1 | Proposed | Archive, soft-delete and restore with defined cascade, index removal and unique-key reuse rules.
- FR-026 | P1 | Proposed | Preview, authorization and `batch_id` undo support for bulk changes.
- FR-027 | P0 | Proposed | Optimistic locking (`version_number` / `ETag` / `If-Match`) to prevent silent overwrites on concurrent edits or imports.
- FR-028 | P0 | Proposed | Immutable `RecordVersion` snapshots, visual diff and restore-as-new-version semantics.

## Knowledge and AI Resources
- FR-030 | P0 | Proposed | Knowledge articles with sources, tags, owner, status, `KnowledgeVersion` and review date.
- FR-031 | P0 | Proposed | Skill specifications with inputs, outputs, procedure, dependencies, scopes, tests and `SkillVersion`.
- FR-032 | P0 | Proposed | Prompt templates with variables, constraints, examples, tests and `PromptVersion` (copy-only MVP).
- FR-033 | P0 | Proposed | SOP/playbooks linked to skills and knowledge with `SOPVersion`.
- FR-034 | P1 | Proposed | Tool references storing metadata and secret reference IDs only (zero plaintext credentials).
- FR-035 | P1 | Proposed | Evaluation datasets with synthetic/real labels, licensing/provenance, PII-scrub confirmation and expected outcomes.
- FR-036 | P0 | Proposed | AI-generated or drafted content stays `Draft` until approved by an authorized human.
- FR-037 | P0 | Proposed | Version pinning between published Skills, Prompts, SOPs, Knowledge and Tools to prevent silent drift.
- FR-038 | P2 | Proposed | Multilingual knowledge articles, prompts and taxonomy labels.

## Documents, Sources and Lineage
- FR-040 | P0 | Proposed | Secure upload with strict MIME/magic-byte check, size limits and safe internal filename.
- FR-041 | P0 | Proposed | SHA-256 checksum, classification, owner, `DocumentVersion` and normalized entity links (`EntityFileLink`).
- FR-042 | P1 | Proposed | Sandboxed preview, OCR, text extraction (marked derived) and permission-aware indexing.
- FR-043 | P1 | Proposed | Document restore-as-new-version, retention clock and `LegalHold` enforcement.
- FR-044 | P0 | Proposed | Field-level `SourceReference` (linking exact field/claim to source version or archived URL snapshot).
- FR-045 | P1 | Proposed | Lineage graph and automated downstream staleness alerts when source documents are superseded, retracted or deleted.

## Data Quality, Verification and MDM
- FR-050 | P0 | Proposed | Automated field, cross-field and required-value checks with deterministic error codes.
- FR-051 | P0 | Proposed | Exact-match and normalized fuzzy duplicate candidate detection (never silent auto-merge).
- FR-052 | P0 | Proposed | Human verification (separate from quality score) with evidence snapshot; auto-downgrades to `Needs Review` on material edit.
- FR-053 | P1 | Proposed | Automated expiry, staleness and review reminders via `Notification`.
- FR-054 | P0 | Proposed | `QualityRule` engine and `QualityIssue` queue with severity (`blocker`, `warning`, `info`), assignment and resolution tracking.
- FR-055 | P1 | Proposed | Time-bound `QualityWaiver` exceptions requiring reason, approver and expiry date.
- FR-056 | P1 | Proposed | Controlled duplicate merge with survivorship rules, `AliasRedirect` for old IDs/references and unmerge recovery.
- FR-057 | P0 | Proposed | Controlled `Tag`, `Taxonomy` and `Collection` governance with synonym mapping and canonicalization.
- FR-058 | P1 | Proposed | Measurable Data Quality KPI dashboard (completeness, staleness, verified %, duplicate backlog, orphan count).

## Search, Import/Export and Migration
- FR-060 | P0 | Proposed | Permission-first search across IDs (including `AliasRedirect`), titles, categories, tags and permitted fields.
- FR-061 | P1 | Proposed | Advanced filters, sorting and personal/shared `SavedView` definitions.
- FR-062 | P1 | Proposed | CSV/XLSX import with encoding/BOM/Devanagari handling, explicit date/decimal locale, formula-injection guard, dry run, upsert keys, multi-sheet rules and two-pass relation import.
- FR-063 | P1 | Proposed | Controlled CSV/XLSX/JSON export with formula neutralization, field masking, row limits, expiring signed links and revocation.
- FR-064 | P1 | Proposed | Idempotent import/bulk jobs (`IdempotencyKey`), transactional staging, row-level errors and `BatchOperation` rollback/undo.
- FR-065 | P2 | Proposed | Semantic search with `EmbeddingRecord` metadata, `CitationAnchor` links and keyword fallback (similarity is not verification).
- FR-066 | P1 | Proposed | Formal migration pipeline preserving source IDs, checksums, counts, staging rehearsal and owner sign-off.
- FR-067 | P0 | Proposed | Synchronous ACL/classification/delete revocation in search and vector indexes so restricted or deleted data never leaks.

## Governance, Security, Privacy and Recovery
- FR-070 | P0 | Proposed | Default-deny granular RBAC with separation of duties and logged security denials.
- FR-071 | P0 | Proposed | Append-only `AuditEvent` with explicit non-PII safe diff allowlist.
- FR-072 | P1 | Proposed | Diff and restore across all versioned entities (`Record`, `Document`, `KnowledgeItem`, `Skill`, `PromptTemplate`, `SOP`).
- FR-073 | P1 | Proposed | Encrypted, point-in-time consistent DB + object-storage backups, WORM immutability and documented restore drills.
- FR-074 | P0 | Proposed | Enforced 4-level Classification Matrix (`Public`, `Internal`, `Confidential`, `Restricted`) covering storage, export, copy, MFA and AI transmission.
- FR-075 | P1 | Proposed | `RetentionPolicy` engine with deterministic clock-start triggers, conflict resolution (`longest-wins` unless legally overridden) and automated disposal review.
- FR-076 | P1 | Proposed | `LegalHold` lock overriding routine deletion and retention expiry across records, files and versions.
- FR-077 | P1 | Proposed | Privacy & DSR/DPDP compliance: PII field tagging, consent records, access/correction export and multi-layer erasure propagation (including crypto-shredding where immutable).
- FR-078 | P1 | Proposed | Automated DB↔S3 reconciliation scrubber detecting missing files, checksum mismatches and orphan blobs.

## AI Assistance and Guardrails
- FR-080 | P2 | Proposed | Controlled AI proposals for extraction, tagging, summaries, duplicate hints and drafts with visible human review status.
- FR-081 | P2 | Proposed | Prompt-injection defense treating uploaded/external content strictly as untrusted data, never system instructions.
- FR-082 | P2 | Proposed | Provider-independent adapters (LLM, embeddings, OCR) with token/file/batch/retry/spend caps.
- FR-083 | P2 | Proposed | Mandatory pre-rollout AI evaluation suite covering accuracy, citation fidelity, hallucinations, permission leakage and injection resistance.

## API, Webhooks and Automation
- FR-090 | P1 | Proposed | Versioned REST API `/api/v1` with OpenAPI spec, consistent error envelope, cursor pagination, `ETag`/`If-Match` and `IdempotencyKey`.
- FR-091 | P1 | Proposed | Scoped `ServiceAccount` API credentials with least privilege, rotation and consumer contract tests.
- FR-092 | P2 | Proposed | Signed webhooks with replay protection, bounded retries, dead-letter queue and endpoint verification.
- FR-093 | P0 | Proposed | Automated runtime guardrails and mistake-proofing rules documented in `docs/18-automation-and-error-prevention.md`.
- FR-094 | P0 | Proposed | Automated CI/local documentation consistency check (`scripts/validate_docs.py`) preventing link, ID, status, field-type and secret errors.

## Marketing, Content and Channel Playbooks (Library & Contracts Only)
- FR-100 | P1 | Proposed | Governed `Campaign` and `Offer` catalog with validity dates, exact currency pricing, disclaimers and automatic expiry exclusion from active APIs.
- FR-101 | P1 | Proposed | Governed `ContentAsset` / `ContentAssetVersion` and `BrandGuideline` library with media links, platform specs, rights/licensing, SHA-256 duplicate checks and multilingual copy.
- FR-102 | P1 | Proposed | Governed `ServicePlaybook` / `ServicePlaybookVersion` defining intake guide, document checklist, payment milestone metadata, follow-up schedule, escalation triggers and pinned resource versions.
- FR-103 | P0 | Proposed | Strict OTP zero-storage guardrail: playbooks define pre-OTP readiness messages and retry caps, while live OTP values are blocked from storage in DMS records, chats, prompts, logs, audit and backups.
- FR-104 | P1 | Proposed | Governed `MessageTemplate` / `MessageTemplateVersion` (WhatsApp/SMS/Email/AI-Call scripts with variables, expiry and secret/PII scanning).
- FR-105 | P1 | Proposed | `CommunicationPolicy` defining quiet hours (timezone-aware), frequency caps, AI disclosure, opt-out rules, no-guess/no-unilateral-refusal guardrails and `automation_tier` (`manual_only` → `connected_ecosystem`).
- FR-106 | P2 | Proposed | Read-only `/api/v1` integration contracts for separate external tools (WhatsApp, AI Calling, Facebook/Social, Calculator, ERP, Task Manager) — zero direct execution or DB coupling inside DMS.

## Acceptance Criteria
Unauthorized export or restricted read is denied at the API level; concurrent edits return `409 Conflict` instead of overwriting; schema changes cannot silently erase values; edited verified records downgrade automatically; failed/partial imports report every row with zero silent skips; restores create a new version; search and vectors revoke access immediately on ACL change or delete; CSV/XLSX exports neutralize formulas; AI suggestions never auto-verify or self-publish; `python3 scripts/validate_docs.py` exits `0`.
