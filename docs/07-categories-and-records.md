# 07 — Categories, Schemas and Records
A category is a configurable classification with its own schema, form, lifecycle, retention, duplicate rules and default access policy. It is a data container, not an operational business module.

## Category settings
Immutable `key`; `public_ref` prefix (e.g., `VEND`, `SERV`, `PRIC`); display name (+ `i18n` labels); description; owner; active/disabled; current `SchemaVersion`; allowed lifecycle subset; `RetentionPolicy`; default `Classification`; searchable fields; `unique_key_policy` (including whether soft-deleted keys stay reserved); `review_interval_days`; duplicate strategy (canonicalization + matching keys).

## Canonical field types (24)
Synchronized automatically with `docs/02-functional-requirements.md` via `scripts/validate_docs.py`:
<!-- field-types:start -->
- `text`: short single-line text (trimmed, max length enforced)
- `long_text`: multi-line text or markdown (sanitized on render)
- `integer`: whole number (min/max bounds)
- `decimal`: exact fixed-precision numeric (`NUMERIC`, never binary float)
- `currency`: exact `NUMERIC(18,4)` + explicit ISO-4217 currency code + explicit rounding mode (`HALF_UP`); FX normalization optional via reference rate
- `percentage`: exact decimal percent (default `0..100`, configurable)
- `boolean`: true/false
- `date`: calendar date (`YYYY-MM-DD`, timezone-neutral)
- `datetime`: timestamp stored in UTC ISO-8601 (`YYYY-MM-DDTHH:MM:SSZ`)
- `duration`: structured duration (`value` + `unit`, normalized internally)
- `email`: normalized lowercase email with syntax validation
- `phone`: normalized E.164 (`+91...`) preserving original display value
- `url`: validated `http`/`https` URL (blocks `javascript:` and `data:` schemes)
- `identifier`: external identifier (SKU, HSN, GSTIN, PAN, PIN, etc.) with regex/checksum rule
- `locale`: BCP-47 language/region code (e.g., `en-IN`, `hi-IN`)
- `address`: structured postal address (`line`, `city`, `state`, `postal_code`, `country_code`)
- `geo`: validated `latitude` (`-90..90`) and `longitude` (`-180..180`)
- `select`: single option from controlled list
- `multi_select`: unique options from controlled list
- `relation`: typed record link stored in `RecordRelation` (never orphaned JSONB-only ID)
- `file_reference`: document link stored in `EntityFileLink` (never orphaned JSONB-only ID)
- `repeatable_group`: bounded, schema-validated list of structured sub-items (e.g., price tiers, contacts)
- `controlled_json`: schema-validated JSON object (size-bounded, secret-blocked)
- `computed`: read-only derived field using safe declarative expressions (never arbitrary code)
<!-- field-types:end -->

Each field also defines: immutable `key`, `alias_keys[]`, label (+ optional `i18n` labels), help text, `required`, `required_rollout`, default value, single-field validation, cross-field rules, options, conditional visibility/editability, `searchable` flag, `classification`, `pii_flag` / `pii_type`, and display order.

## Record rules
- **Default state:** `Draft`.
- **Identifiers:** immutable UUID + auto-generated `public_ref` (`<CAT_PREFIX>-<YYYY>-<SEQ>`).
- **Concurrency:** every save sends `If-Match` / `version_number`; stale writes return `409 Conflict` with side-by-side diff (never silent overwrite).
- **Meaningful change definition:** changes to business fields, title, lifecycle status, verification-relevant fields, `relation`/`file_reference` links, or classification create a new `RecordVersion`. Pure UI preferences, read counts, or whitespace-only no-ops do **not** bump versions.
- **Verification invalidation:** editing a field covered by an active `Verification` automatically moves `verification_state` to `Needs Review` (preserving prior verification history).
- **Save vs submit:** separate **Save Draft** and **Submit for Review** actions; `blocker` quality issues block submission automatically.
- **Tags & vocabularies:** free-text sprawl prevented via canonical `Tag`/`Taxonomy` autocomplete and synonym mapping.
- **Deletion & reuse:** soft-delete first; unique keys remain reserved according to category `unique_key_policy`; linked records/documents trigger dependency warnings; permanent deletion is restricted and blocked under `LegalHold`.
- **Duplicates:** canonicalized exact checks run first; fuzzy match only suggests candidates — never silently merges.

## No-code changes and safe schema evolution
1. Admin edits categories, fields, cross-field rules, options and layout in the visual builder.
2. System auto-validates schema, checks reserved keys and detects circular `computed` / visibility references.
3. **Publish impact report** lists affected record count, renamed/removed/type-changed fields, conversion errors and data-loss risk.
4. **Immutable field keys:** renaming a label keeps the same key; renaming a key keeps `alias_keys[]` so old exports/APIs still map cleanly.
5. **Backfill modes:** choose `lazy` (records stay pinned to prior `schema_version_id` and upgrade on next edit) or `eager` (background batched migration with dry-run, checksum check and rollback).
6. **New required fields:** default rollout is `on_next_edit` (flags existing records as `warning` in `QualityIssue` rather than silently corrupting 10,000 existing rows); `immediate` requires explicit default value + owner approval.
7. Destructive changes require approval, pre-change backup confirmation and rollback plan. Old `SchemaVersion` definitions are retained forever to interpret historical `RecordVersion` snapshots.

## Multilingual data support
- Default workspace locale (e.g., `en-IN` or `hi-IN`) with optional translations in `i18n_labels` and `i18n_titles`.
- Fallback chain: requested locale → workspace default → first populated value. Never display empty blank labels.

## Example categories
Service Reference (requirements/steps/sources); Vendor Reference (coverage/contact/GSTIN/capabilities/verification); Pricing Reference (amount/`currency`/effective dates/source); Research Note; Knowledge Item; Skill; Prompt; SOP; Tool Reference.
