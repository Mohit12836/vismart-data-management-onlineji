# 12 — Search, Discovery and Relationships
## Search capabilities
Exact ID / `public_ref` (resolving `AliasRedirect` transparently); keyword (Unicode/Devanagari-safe tokenization); field filters (indexed hot columns + validated metadata); document full text (derived OCR marked clearly); relationship traversal; semantic search later (`P2`).

## Safety & synchronous ACL revocation
- **Permission filtering runs before scoring, ranking and snippet generation** — never leak restricted titles, counts or snippets.
- **Synchronous revocation (`acl_epoch`):** whenever a record/document changes classification (e.g., `Internal → Restricted`), loses access grants, is soft-deleted or merged, the API transaction **atomically increments `acl_epoch` / removes active index entries** before responding. Search and vector queries filter against live `acl_epoch` + permissions so async reindex lag can **never** leak stale restricted data.
- Pagination, stable sort, safe XSS-escaped highlighting, freshness/verification badges, personal/shared `SavedView`, minimal non-sensitive search telemetry.

## Filters
Category, lifecycle status, verification state, quality severity, canonical tags, owner, locale/region, source type, classification, date ranges, `review_due_at`, `legal_hold_active` and configured searchable fields.

## Relationships (`RecordRelation`)
Configurable types: `related_to`, `supplied_by`, `documented_by`, `derived_from`, `supersedes`, `duplicate_of`, `used_by_skill`, `referenced_by_prompt`, `follows_sop`, `tested_by`.
Each relation stores: `source_type/id`, `target_type/id`, `relation_type`, `inverse_label`, optional **temporal validity (`valid_from`, `valid_to`)**, `status`, optional `confidence`, creator, UTC timestamp and metadata.

## Graph safety rules
- Validate both endpoints exist and caller has view/link permission on both sides.
- Prevent prohibited self-links and duplicate active tuples.
- **Automated DAG cycle detection:** `supersedes` and `derived_from` reject any link creating a loop (`A → B → A`).
- Enforce category-level cardinality limits; cap UI graph traversal depth to prevent recursive UI loops.
- Preserve relation links cleanly in authorized exports; **warn and block casual archive/delete** when active downstream dependencies exist.
- Soft-deleted targets automatically mark incoming active views as `archived_target` without silently deleting history.

## Semantic search (later, P2)
- Embed **only** content the workspace/policy permits (never `Restricted` unless explicitly approved).
- Store `model_name`, `model_version`, `classification`, `acl_epoch` and `CitationAnchor` on every `EmbeddingRecord`.
- Rebuild automatically on content/model change; purge immediately on delete/erasure/downgrade.
- Always cite original records/anchors. **Similarity is never verification.** Keep deterministic keyword search as fallback.
