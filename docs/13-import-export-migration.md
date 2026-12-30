# 13 — Import, Export and Migration
## Import formats
MVP: CSV and XLSX. Later: JSON and API migration.

## Workflow
Choose category → upload → inspect columns/rows → map fields → set date/decimal/encoding rules → dry-run validation → inspect valid/invalid/duplicate rows → confirm → background process → report accepted/rejected/duplicate totals and row errors.

## Safety
Idempotency key; no silent skipping; permission checks per field; no overwrite unless selected and authorized; preview bulk updates; log actor/file checksum/mapping/options; report partial failures precisely; rollback where supported.

## Export
CSV/XLSX/JSON. Include selected fields and related data only when requested and authorized. Temporary exports expire. Require export permission; mask restricted fields; large exports may require approval; audit filters, scope, actor, time and result. No automatic emailing by default.

## Migration
Map old categories/fields; preserve source IDs; validate counts/checksums; reconcile rejected/transformed values; retain migration log and source archive; test in staging; owner signs off before production.
