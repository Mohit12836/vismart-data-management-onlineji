# 07 — Categories, Schemas and Records
A category is a configurable classification with its own schema, form, lifecycle, retention and default access policy. It is a data container, not an operational business module.

## Category settings
Stable key; display name; description; owner; active/disabled; schema version; lifecycle; retention; default access; searchable fields; duplicate strategy.

## Field types and properties
Short/long text; integer; decimal; currency with explicit currency code; boolean; date/datetime; email; phone; URL; single/multi-select; record relation; file reference; controlled JSON.
Each field has stable key, label, help, type, required/default, validation, options, visibility/editability, search flag, sensitivity and order.

## Record rules
Draft by default; immutable internal ID; history on meaningful changes; separate save and submit-for-review; reversible archive; restricted permanent deletion. Duplicate detection suggests candidates and never silently merges.

## No-code changes and migration safety
Admin adds categories, fields, options, validation and form sections in a visual builder. Preview and version before publishing. Validate schema; identify affected records; detect renamed/removed/type-changed fields; show conversion/data-loss risks; require approval for destructive changes; retain old schema; back up and plan rollback.

## Example categories
Service Reference (requirements/steps/sources); Vendor Reference (coverage/contact/capabilities/verification); Pricing Reference (amount/currency/effective dates/source); Research Note; Skill; Prompt; SOP; Tool Reference.
