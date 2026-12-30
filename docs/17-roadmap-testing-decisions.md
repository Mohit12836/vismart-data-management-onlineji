# 17 — Roadmap, Testing and Open Decisions
## Phases and exit gates
- **Phase 0 — Product clarification (current):** approve scope, exclusions, roles, initial categories, classification matrix, KPI targets, wireframes, ERD, hosting spike and Open Decisions below. **Exit:** owner approves & `python3 scripts/validate_docs.py` passes.
- **Phase 1 — Foundation:** auth, `Workspace` isolation (`workspace_id` + RLS readiness), app shell, DB migrations, reference seed data, `AuditEvent` (non-PII allowlist), RBAC & `acl_epoch` foundation. **Exit:** safe authenticated access + zero unauthorized leaks.
- **Phase 2 — Categories & records:** category manager, `SchemaVersion`, all 24 canonical field types, CRUD, `public_ref`, optimistic locking (`ETag`/`If-Match`), `RecordVersion`, `Tag`/`Taxonomy`, `RecordRelation` (with DAG checks). **Exit:** owner configures categories without code; concurrent edits return `409 Conflict`.
- **Phase 3 — Knowledge & AI resources:** `KnowledgeItem`, `Skill`, `PromptTemplate`, `SOP`, `ToolReference` (secret refs only), `ResourcePin` version pinning, review/publish lifecycle, auto secret scan. **Exit:** review/publish works with zero silent drift.
- **Phase 4 — Documents, lineage & search:** private object storage, magic-byte check, scan, `DocumentVersion`, OCR/`CitationAnchor`, field-level `SourceReference`, `LineageEdge`, Unicode/Devanagari permission-first search with synchronous `acl_epoch` revocation. **Exit:** secure discovery + instant revocation tested.
- **Phase 5 — Quality, privacy & governance:** `QualityRule`/`QualityIssue`/`QualityWaiver`, verification + auto-invalidation, canonicalization/merge/`AliasRedirect`/unmerge, `RetentionPolicy`, `LegalHold`, `PrivacyRequest` (DSR) & classification enforcement matrix. **Exit:** auditable governance & privacy propagation verified.
- **Phase 6 — Import/export & reliability:** CSV/XLSX import (encoding, date locale, formula guard, two-pass links, dry-run, `BatchOperation` undo), safe revocable export, DB↔S3 manifest backups, WORM lock, reconciliation scrubber, isolated restore drill + erasure replay. **Exit:** recovery meets approved RPO/RTO.
- **Phase 7 — AI assistance:** extraction/tagging suggestions, semantic search (`EmbeddingRecord`), drafting and `EvaluationCase` suite. **Exit:** security/accuracy/injection/leakage/cost tests pass.
- **Phase 8 — API integration:** `/api/v1`, OpenAPI 3.1, `ServiceAccount` scopes, signed webhooks, consumer contract tests. **Exit:** zero direct DB coupling.

## Comprehensive test matrix
- **Unit:** validators (24 field types, cross-field rules, currency precision, E.164, Devanagari), policy decisions, lifecycle guards, DAG cycle detection, canonicalization, formula neutralization.
- **Integration:** DB constraints/RLS, `ON DELETE RESTRICT`, `EntityFileLink`, optimistic locking (`409`), `IdempotencyKey`, queue retries, DB↔S3 manifest sync, `acl_epoch` synchronous revocation.
- **UI & Accessibility:** dynamic forms, `409` conflict diff dialog, keyboard flows, contrast, screen-reader tables, mobile responsiveness.
- **Security & Privacy:** IDOR, cross-workspace leakage, auth bypass, magic-byte spoofing, zip/macro rejection, secret leakage in prompts/logs/audit, SQL/XSS/formula injection, DSR 7-layer erasure + tombstone replay, `LegalHold` block tests.
- **Import/Export:** malformed rows, UTF-8/BOM/Hindi text, `DD/MM` vs `MM/DD`, merged cells, two-pass links, duplicate upsert, idempotent retry, batch undo, export link revocation.
- **Search & AI:** relevance, zero restricted snippet leaks, instant revocation on ACL downgrade, citation anchor accuracy, prompt injection, hallucination & output-schema validation.
- **Recovery & Performance:** full isolated DB+S3 restore drill, orphan/checksum scrubber, realistic record/file volume benchmarks.

## Release checklist
Acceptance criteria pass; migrations & rollbacks reviewed; API/UI authorization tested; zero secrets in source/logs/audit; classification matrix verified; WORM backup & restore drill recorded; monitoring & alerts active; `python3 scripts/validate_docs.py` exits `0`; docs updated; owner sign-off recorded.

## Open decisions — owner approval required before Phase 1 coding
1. Backend: FastAPI (Python) or NestJS (TypeScript)?
2. Built-in auth or external identity provider (SSO/OAuth)?
3. Single or multiple workspaces initially? *(Note: `workspace_id` is in the model from Day 1 regardless.)*
4. Initial categories, `public_ref` prefixes and starter fields?
5. Classification rules sign-off & retention durations per category?
6. Hosting region & separate immutable (WORM) backup location?
7. Target RPO / RTO and Data Quality KPI targets?
8. Required file formats & max upload/import/export limits?
9. Allowed AI providers for `Internal`/`Confidential` data (confirm `Restricted` stays blocked)?
10. Semantic search in MVP or Phase 7?
11. Approvers for schemas, categories, skills, prompts, merges and `QualityWaiver`?
12. Expected users, records, files and average file size?
13. Default workspace locale (`en-IN` vs `hi-IN`) & required translation languages?
14. Currency rounding/FX source if multi-currency pricing comparisons are enabled?
15. Default quiet hours (`Asia/Kolkata` window) & consent/opt-out rules for promotional vs transactional messages/AI calls?
16. Initial `Campaign`, `ContentAsset` & `ServicePlaybook` categories (starting at `manual_only` Stage 1)?

Work one phase at a time. Explain simply, show examples, obtain owner approval, then implement. Never call a feature complete until code and automated tests pass.
