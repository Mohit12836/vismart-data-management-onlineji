# 05 — System Architecture
## Approach
Start as a modular monolith with clean domain boundaries. Split services only when scale or operational evidence justifies it.

## Components
1. Web UI.
2. Application API and authorization.
3. Domain modules: categories, records, relationships, files, knowledge, AI resources, quality, imports and governance.
4. PostgreSQL for structured data.
5. Private S3-compatible object storage.
6. Background workers for OCR, indexing, imports, review scheduling and backups.
7. Search: PostgreSQL full-text first; dedicated/semantic search later.
8. Versioned REST API and webhooks.
9. Logs, metrics, traces, alerts and health checks.

## Candidate stack
Frontend Next.js/React + TypeScript. Backend choose one: FastAPI/Python or NestJS/TypeScript after a vertical-slice spike. PostgreSQL; S3-compatible storage; Redis/queue only when needed; containers; TLS; automated backups. Do not build two backend stacks simultaneously.

## Data boundaries and flows
Database stores structured records/metadata (`workspace_id` + RLS ready). Normalized join tables (`RecordRelation`, `EntityFileLink`) guarantee referential integrity; `JSONB` holds validated scalars/groups only. Object storage holds files. Secrets belong in a secret manager, never ordinary records or prompts. Search indexes and embeddings are derived, rebuildable and gated by synchronous `acl_epoch`. Audit is append-only (non-PII allowlist).
Request: browser → authenticated API → policy + classification check → `If-Match` / `Idempotency-Key` check → domain service → DB/object store + `acl_epoch` bump → audit → response.
Worker: validate job scope → process idempotently → update lineage/indexes → audit/notify.

## Security and reliability
TLS; encryption at rest; secure sessions; CSRF protections where relevant; rate limits; validation; magic-byte upload scanning; formula-injection neutralization; signed short-lived downloads; least privilege; secret rotation; dependency & secret scanning; automated DB↔S3 scrubber; WORM immutable manifest backups; bounded retries and dead-letter handling.

## Environments and scale
Separate local, staging and production credentials/databases/storage. Never copy production personal data into development without sanitization. Begin with indexed queries, pagination, background jobs and object storage. Add cache, dedicated search, replicas or service separation only after measurement.
