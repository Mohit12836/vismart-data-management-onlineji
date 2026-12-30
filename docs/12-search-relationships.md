# 12 — Search, Discovery and Relationships
## Search
Exact ID/reference; keyword; field filters; document full text; relationship traversal; semantic search later.

## Requirements
Permission filtering before results/snippets; pagination and stable sort; safe highlighting; source/freshness metadata; saved personal/shared searches; minimal sensitive telemetry.

## Filters
Category, status, verification, tags, owner, region, source type, date range, review due date and configured fields.

## Relationships
Configurable types: related_to, supplied_by, documented_by, derived_from, supersedes, duplicate_of, used_by_skill, referenced_by_prompt, follows_sop, tested_by. Store endpoints, type, creator, time and metadata.

## Safety
Validate endpoints and permissions; prevent prohibited self-links; define cardinality; prevent recursive UI loops; preserve links in exports; warn before archive/delete with dependencies.

## Semantic search (later)
Only embed content the user may access. Store model/version. Rebuild on content/model change. Cite original records. Similarity is not verification. Keep keyword fallback.
