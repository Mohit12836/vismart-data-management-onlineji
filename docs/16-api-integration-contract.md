# 16 — API and Future Integration Contract
DMS is independently usable. Other VISMART products integrate through authenticated, versioned APIs, never direct database access.

## Conventions
Base path: /api/v1. JSON; UUIDs; UTC ISO-8601 timestamps; cursor/page pagination; consistent error envelope; idempotency keys; request IDs; rate limits; scoped API credentials.

## Candidate endpoints
GET /categories; GET /categories/{id}/schema; GET/POST /records; GET/PATCH /records/{id}; GET/POST /records/{id}/relationships; GET /knowledge; GET /skills; GET /prompts; GET /sops; GET /documents/{id}/metadata; POST /imports; GET /imports/{job_id}; POST /exports; restricted GET /audit/events.
Final API design requires threat modeling and authorization review.

## Future webhooks
record.created, record.updated, record.verified, record.archived, knowledge.published, skill.published, prompt.updated, document.processed, import.completed. Use signatures, retries, replay protection and endpoint verification.

## Integration boundary
Separate future consumers may include Business Management, CRM, Marketing, Finance, Automation and AI Agent Management. They own their workflows; DMS exposes authorized data/resource APIs only.

## Compatibility
Version API independently from UI; deprecate with notice; publish OpenAPI; maintain contract tests and service accounts with minimum scopes.
