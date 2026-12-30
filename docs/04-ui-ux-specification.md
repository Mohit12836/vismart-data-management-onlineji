# 04 — UI/UX Specification
## Design goals
Professional, calm, clear, desktop-first for data work and responsive on mobile. Plain-language labels, safe defaults, visible status and no silent destructive actions.

## Global shell
Left navigation; top bar with global search, notifications, help and profile; breadcrumb/title/action row; main content; optional contextual panel. Show staging/production environment.

## Tables and forms
Tables need search, filter chips, advanced filters, column chooser, sort, pagination, `SavedView`, empty/loading/error/no-access states. Bulk selection shows count, requires preview and offers time-bound Undo (`batch_id`). Export appears only when permitted and labels formula-safe exports clearly.
Forms use logical sections, required markers, inline field + cross-field validation, help, unsaved-change warning, `409 Conflict` side-by-side diff dialog (never silent overwrite) and explicit Save Draft / Submit for Review actions.

## Record and resource details
Record header: title, `public_ref`, category, lifecycle, verification (plus `Needs Review` auto-downgrade badge), quality severity badges (`blocker`/`warning`/`info`), `LegalHold` lock icon, classification pill, last update. Tabs: overview, fields, relationships, documents, knowledge, sources (field-level), verification, quality/waivers, versions and restricted activity.
Skill screen: purpose/triggers; inputs; outputs; procedure; pinned knowledge/prompts/SOPs/tools (`ResourcePin` + upgrade-available badge); permissions; safety; examples; tests; evaluation; changelog.
Prompt screen: purpose, body, variables/types, examples, expected output, constraints, compatibility notes, tests and version. Copy only; execution outside DMS MVP.

## Schema builder
Field palette, form canvas, properties panel, live preview, validation and publish impact. Keyboard-accessible alternative to drag/drop.

## Accessibility
Keyboard navigation, visible focus, labelled controls, sufficient contrast, status not color-only, screen-reader-friendly tables and reduced-motion support.
