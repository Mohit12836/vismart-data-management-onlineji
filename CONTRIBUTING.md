# Contribution Rules

1. Keep this repository limited to the standalone VISMART Data Management System.
2. Do not merge CRM, finance, marketing, social publishing, business workflows or agent orchestration implementation scope here.
3. Distinguish proposed design from implemented software.
4. Use stable requirement IDs (`FR-###`) with priority (`P0`/`P1`/`P2`) and status label (`- FR-### | P0 | Proposed | ...`), and use consistent entity names matching `docs/06-data-model.md`.
5. Update `README.md` when adding or renaming docs.
6. Keep the canonical field-type list synchronized between `docs/02-functional-requirements.md` and `docs/07-categories-and-records.md`.
7. Record architecture decisions and migrations.
8. Never commit API keys, tokens, passwords, customer data, private exports or production backups.
9. Run `python3 scripts/validate_docs.py` before committing; fix all errors before merge.
10. Add acceptance criteria and tests for new requirements.
11. Document breaking changes and migration/deprecation paths.
12. Security, privacy, retention, deletion, export and AI data-use changes require owner review.

Status labels: `Proposed`, `Approved`, `In Development`, `Implemented`, `Deferred`, `Deprecated`. Documentation alone does not prove implementation.
