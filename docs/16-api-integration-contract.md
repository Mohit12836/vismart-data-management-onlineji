# 16 — API and Future Integration Contract
DMS is independently usable. Other VISMART products integrate strictly through authenticated, versioned APIs — **never direct database or object-storage access**.

## Conventions
- Base path: `/api/v1`
- JSON; immutable UUIDs (`workspace_id` scoped by credential); UTC ISO-8601 timestamps; calendar `DATE` (`YYYY-MM-DD`); exact decimal strings for `decimal`/`currency` (never floats!).
- Cursor pagination; consistent error envelope (`code`, `message`, `field_errors[]`, `request_id`, `doc_hint`).
- **Optimistic locking:** responses return `ETag` (`version_number`); mutating requests (`PATCH`/`PUT`/`DELETE`) **must** pass `If-Match` — stale writes return `409 Conflict` with current server version summary.
- **Idempotency:** mutating `POST` operations accept `Idempotency-Key` stored in `IdempotencyKey` (safe automatic retries without duplicate records).
- **`AliasRedirect` handling:** requests for merged/retired UUIDs or `public_ref` return canonical pointer (`301`/`canonical_id` metadata) so consumers never break silently.
- Rate limits, request IDs and scoped `ServiceAccount` credentials.

## Candidate endpoints
- Categories & schemas: `GET /categories`; `GET /categories/{id}/schema`
- Records & relations: `GET/POST /records`; `GET/PATCH /records/{id}`; `GET /records/{id}/versions`; `GET/POST /records/{id}/relationships`; `GET /records/{id}/quality-issues`
- Resources: `GET /knowledge`; `GET /skills`; `GET /prompts`; `GET /sops` (including pinned version references)
- Documents: `GET /documents/{id}/metadata`; `POST /documents/{id}/download-link` (short-lived signed URL)
- Marketing, content & channel playbooks (library only): `GET /campaigns`; `GET /offers/active`; `GET /content-assets`; `GET /brand-guidelines`; `GET /service-playbooks`; `GET /message-templates`; `GET /communication-policies` *(APIs **reject/never store** live OTP values)*
- Quality/Verification: `GET /quality/issues`; `POST /verifications`
- Bulk/IO: `POST /imports`; `GET /imports/{job_id}`; `POST /batches/{batch_id}/undo`; `POST /exports`
- Governance (restricted): `GET /audit/events`; `POST /privacy-requests`; `GET /legal-holds`

Final API design requires threat modeling, rate-limit sizing and authorization review.

## Future webhooks
`record.created`, `record.updated`, `record.verified`, `record.verification_invalidated`, `record.merged`, `record.archived`, `knowledge.published`, `skill.published`, `prompt.updated`, `content.published`, `offer.expired`, `playbook.published`, `policy.updated`, `document.processed`, `source.invalidated`, `import.completed`, `quality.blocker_detected`, `retention.expiring`.
Use HMAC signatures, timestamps, replay protection, exponential backoff retries, dead-letter queue and endpoint verification. Never include `Restricted` plaintext payloads or OTP values in webhooks (send entity ID + change type; consumer fetches with authorized API).

## Integration boundary
Separate future consumers may include Business Management, CRM, Marketing, Finance, Automation and AI Agent Management. They own their workflows; DMS exposes authorized data/resource APIs only.

## Compatibility
Version API independently from UI; deprecate with advance notice & sunset headers; publish OpenAPI 3.1; maintain automated consumer contract tests and minimum-scope service accounts.
