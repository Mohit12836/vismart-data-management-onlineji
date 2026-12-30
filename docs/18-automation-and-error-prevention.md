# 18 — Automation and Error Prevention Playbook
Goal: **make the right action automatic, make common mistakes impossible, and keep daily use super simple.**

## 1. What happens automatically (zero manual effort)

| Area | Automatic action | Mistake prevented |
|---|---|---|
| IDs & isolation | Auto-generate immutable UUID, `public_ref` (`<CAT>-<YYYY>-<SEQ>`) and attach `workspace_id` | Duplicate IDs, missing tenant isolation |
| Concurrent edits | Check `version_number` / `ETag` (`If-Match`) on every save & import upsert | Silent overwrite of another user's work |
| Retries | Enforce `IdempotencyKey` on API writes, imports and webhooks | Double-created records on network retry |
| Input cleanup | Auto-trim, lowercase email, normalize phone to E.164 (`+91...`), Unicode NFC (Hindi/Devanagari safe), uppercase IDs (GSTIN/PAN) | False duplicate misses & messy data |
| Tags | Suggest canonical `Tag` matches & auto-map known synonyms | Tag sprawl (`Vendor` / `vendors` / `supplier`) |
| Validation | Run field, cross-field, cross-record & DAG cycle checks on every save & import | Bad dates, missing currency, circular links |
| Quality queue | Auto-open/auto-close `QualityIssue`; block Submit/Publish on `blocker` severity | Incomplete or broken data going live |
| Verification | Auto-downgrade `Verified` → `Needs Review` on material edit or retracted source | Outdated data falsely shown as verified |
| Resource links | Auto-pin child versions in `ResourcePin` on publish; notify when newer version exists | Silent drift in approved Skills/SOPs |
| Uploads | Auto-check magic bytes, reject macros/executables, malware scan, compute SHA-256, link OCR with `CitationAnchor` | Disguised malware, broken citations |
| Security & Search | Auto-bump `acl_epoch` and strip search/vector access inside the same DB transaction on ACL downgrade or delete | Data leaks during async reindex lag |
| Secret guard | Auto-scan prompts, tools and records to block plaintext API keys/tokens | Accidental secret leaks |
| Import/Export | Auto-detect encoding (UTF-8/BOM), dry-run staging, neutralize spreadsheet formulas (`= + - @`), attach `batch_id` undo | Garbled Hindi text, Excel formula attacks, unrecoverable bad imports |
| Lifecycle & Retention | Auto-remind 30/7 days before review/expiry; resolve policy conflicts via `longest_wins`; block delete under `LegalHold` | Missed reviews, accidental legal deletion |
| Audit & Privacy | Record append-only `AuditEvent` using non-PII allowlist; replay DSR erasure tombstones on every restore drill | PII stuck in audit logs or resurrected after restore |
| Storage integrity | Scheduled DB↔S3 reconciliation scrubber + coordinated snapshot manifest + WORM backup lock | Missing files, silent corruption, ransomware loss |
| Offers & content | Auto-expire `Offer`/`Campaign` after `valid_to` and exclude from `/offers/active` | External tools advertising outdated pricing or offers |
| OTP & channels | Block live OTP-like values from DMS storage/logs; gate APIs with `automation_tier` & `CommunicationPolicy` quiet hours | Leaked OTPs, midnight calls/messages, premature auto-send |
| Specs (this repo) | Run `scripts/validate_docs.py` locally & in CI on every push/PR | Broken links, duplicate `FR-###`, doc drift, committed secrets |

## 2. Safe defaults (super easy UX)
- Every new record starts as **`Draft`**; AI outputs always start as **`AI-Generated Draft`**.
- New required schema fields default to **`on_next_edit`** (existing rows stay safe and show a clear `warning` rather than breaking).
- Classification defaults to **`Internal`** (never accidentally `Public`).
- Files are **private by default**; downloads use short-lived signed links.
- Soft-delete is always first; **permanent delete** is restricted, double-confirmed and blocked by `LegalHold`.
- Merged records keep **`AliasRedirect`** so old links never show `404`.
- Restoring any record, document or resource **creates a new version** — history is never erased.

## 3. What MUST stay human-approved (never auto-executed)
Even with maximum automation, a qualified human must explicitly approve:
1. Factual verification (`Verified` badge).
2. Publishing Skills, Prompts, SOPs or AI-drafted content.
3. Merging duplicate records (and picking survivorship exceptions).
4. Destructive schema changes (dropping/changing field types) & `immediate` required-field backfills.
5. `QualityWaiver` exceptions (never self-approved).
6. Permanent deletion, `LegalHold` placement/release and DSR erasure completion.
7. `Confidential`/`Restricted` bulk exports or external AI transmission.
8. Production data migrations & permission/role changes.
9. Advancing a `ServicePlaybook` `automation_tier` (Stage 1 → 2 → 3 → 4) and publishing `MessageTemplate` / `Offer` / `CommunicationPolicy` changes.

## 4. Simple daily user experience ("no thinking required")
- **One clear next step:** buttons match status (`Save Draft` → `Submit for Review` → `Verify` → `Approve` / `Publish`).
- **Plain-language errors:** every `blocker` or `409 Conflict` explains *what happened*, *which field*, and *how to fix it in one click*.
- **Zero surprise changes:** bulk actions, imports, merges and schema edits **always show a preview first** and support **Undo** where safe.
- **No invisible failures:** every background job, import row, scan, backup and scrubber run reports an explicit status (`OK`, `Warning`, `Failed` with reason).

## 5. Automated Spec Verification (Active Today)
This repository already enforces mistake-proofing on itself via:
- [`scripts/validate_docs.py`](../scripts/validate_docs.py) — zero-dependency Python check.
- [`.github/workflows/docs-check.yml`](../.github/workflows/docs-check.yml) — runs automatically on GitHub pushes and pull requests.
- [`.gitignore`](../.gitignore) — blocks `.env`, keys, exports, backups and scratch files from accidental commits.
