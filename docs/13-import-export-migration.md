# 13 — Import, Export and Migration
## Import formats & limits
MVP: `CSV` and `XLSX` (never macro-enabled `.xlsm`). Later: `JSON` and API migration.
Configured limits (approved in Phase 0): max file size, max rows per batch, max columns and timeout.

## Automated import workflow
Choose category → upload → **auto-detect encoding (UTF-8 / BOM / Windows-1252; safe Devanagari/Hindi NFC)** → inspect sheet/columns (reject/flag merged cells & duplicate headers) → map fields → select **explicit date format/locale (`DD/MM/YYYY` vs `MM/DD/YYYY` vs ISO `YYYY-MM-DD`) & decimal separator** → choose `insert_only` vs `upsert` (with explicit matching key) → **dry-run validation into staging table** → preview accepted/updated/invalid/duplicate rows → confirm → background idempotent batch (`IdempotencyKey`, `BatchOperation`) → row-level outcome report.

## Import safety & mistake-proofing
- **Zero silent skipping:** every row exits with explicit status (`accepted`, `updated`, `rejected`, `duplicate`) plus row number, column name and error code.
- **Spreadsheet formula-injection defense:** cells starting with `=`, `+`, `-`, `@`, `\t` or `\r` are escaped/neutralized unless explicitly typed numeric/negative decimal.
- **Two-pass relational & file import:** Pass 1 creates/updates records and maps source IDs; Pass 2 resolves `relation` and `file_reference` links (unmatched targets land in an explicit unresolved queue, never silently dropped).
- **Atomicity & undo:** choose `all_or_nothing` (single rollback on any blocker) or `valid_rows_only` (partial commit with exact error report). Every batch stores `batch_id` and rollback snapshot for time-bound **one-click batch undo**.
- **Concurrency:** `upsert` checks `version_number`; no silent overwrite of newer concurrent edits.
- **Audit:** log actor, file SHA-256, encoding, date locale, mapping, options, totals and outcomes.
- Permission checks run per field and per classification.

## Export safety & controls
- Formats: `CSV`, `XLSX`, `JSON` (only when caller has `export` permission and classification allows — see `docs/11-access-control-security.md`).
- **Formula neutralization:** prefix untrusted text cells starting with `=`, `+`, `-`, `@`, `\t`, `\r` on CSV/XLSX export so opening in Excel never executes formulas.
- Include selected fields and related records only when requested and authorized; mask `Confidential`/`Restricted` fields by default.
- Enforce row/size limits; require human approval for large or restricted exports.
- Store temporary exports in private storage with **short expiry AND manual revocation** (kill link immediately if leaked). Audit filters, scope, actor, time, row count and outcome. No automatic emailing by default.

## Migration
Map old categories/fields (honoring `alias_keys[]`); preserve legacy source IDs in `AliasRedirect` / `SourceReference`; validate counts and checksums; reconcile every rejected or transformed row; retain migration log and immutable source archive; rehearse in staging; owner signs off before production cutover.
