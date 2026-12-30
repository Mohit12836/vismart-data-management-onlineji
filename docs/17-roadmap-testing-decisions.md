# 17 — Roadmap, Testing and Open Decisions
## Phases and exit gates
0 Product clarification: approve scope, exclusions, roles, initial categories, wireframes, ERD and hosting spike. Exit: owner approves.
1 Foundation: auth, app shell, DB migrations, audit and permissions. Exit: safe authenticated access.
2 Categories/records: category manager, schema versioning, custom fields, CRUD, history, relations. Exit: owner configures categories without code.
3 Knowledge/AI resources: knowledge, skills, prompts, SOPs, tool references, linking/versioning. Exit: review/publish lifecycle works.
4 Documents/search: private storage, metadata, versions, extraction, keyword and permission-aware search. Exit: secure discovery.
5 Quality/governance: validation, duplicate review, verification, lifecycle, granular policies. Exit: auditable governance.
6 Import/export/reliability: CSV/XLSX, controlled export, backups, restore drill, monitoring. Exit: recovery tested.
7 AI assistance: extraction/tagging suggestions, semantic search, drafting and evaluation. Exit: security/accuracy/cost tests pass.
8 API integration: REST, service accounts, optional webhooks, consumer contract tests. Exit: no direct DB coupling.

## Testing
Unit: validators, policy decisions, transitions. Integration: DB, storage, queue, API. UI: journeys/accessibility. Security: IDOR, auth bypass, upload handling, secret leakage, injection. Import: malformed rows, duplicates, retry/idempotency. Search: relevance and leakage. AI: source fidelity, prompt injection, output validation. Recovery: DB/files restore. Performance: realistic record volumes.

## Release checklist
Acceptance criteria pass; migrations reviewed; API/UI authorization tested; no secrets in source/logs; backup verified; monitoring enabled; docs updated; owner sign-off recorded.

## Open decisions — owner approval required
1 Backend: FastAPI or NestJS?
2 Built-in auth or external identity provider?
3 Single or multiple workspaces initially?
4 Initial categories and fields?
5 Classification and retention durations?
6 Hosting region and backup location?
7 RPO/RTO?
8 Required file formats?
9 AI providers allowed for private data?
10 Semantic search in MVP or later?
11 Who approves categories, skills and prompts?
12 Expected users, records, files and average size?

Work one phase at a time. Explain simply, show examples, obtain owner approval, then implement. Never call a feature complete until code and tests pass.
