# 10 — Data Quality, Verification and Lifecycle
## Quality dimensions and KPIs
Completeness, validity, accuracy, consistency, uniqueness, timeliness and traceability. A quality score **never proves factual truth** — always display component checks separately.
Tracked KPIs / SLAs (targets approved by owner in Phase 0):
- % active records complete (zero `blocker` issues)
- % active records verified within review interval
- % stale / past-due records
- Duplicate candidate backlog count & median age
- Orphan file / broken source count (target: `0`)
- Import first-pass success rate

## Automated QualityRule engine & QualityIssue queue
Every rule runs automatically on create/edit/import/schedule and creates or auto-closes a `QualityIssue`:
- **Issue types:** missing required value; invalid format; cross-field violation; cross-record violation; duplicate candidate; conflicting values across sources; broken/retracted source; stale/expired data; unverified claim; missing evidence; broken relation; uncertain OCR; schema mismatch; DAG cycle.
- **Severities:**
  - `blocker` — automatically blocks Submit for Review / Publish / Approve.
  - `warning` — allowed in Draft/Review with visible badge; blocks bulk activation unless waived.
  - `info` — advisory hint only.
- **Cross-field & cross-record rules:** declarative checks (e.g., `effective_to >= effective_from`, `currency` required when `amount` is set, conditional required based on another field, no cycles in `supersedes`/`derived_from`).
- **QualityWaiver (exception flow):** if a known `warning` or owner-approved exception must proceed, record a time-bound `QualityWaiver` with mandatory reason, approver (never self-approved) and expiry date. Expired waivers automatically reopen the issue.

## Verification & automatic invalidation
- Store entity, `entity_version_number`, exact `fields_checked[]`, `source_reference_ids[]` (field-level where applicable), reviewer, decision (`verified`/`partial`/`rejected`/`needs_evidence`), reason, timestamp, `next_review_at` and policy version.
- Keep `verification_state` strictly separate from quality score and lifecycle status.
- **Auto-invalidation rule:** any material edit to a verified field, or retraction/superseding of a supporting `SourceReference`, automatically sets `verification_state = Needs Review` and logs `invalidated_by_version` (prior verification stays immutable in history).

## Lifecycle
Records: `Draft → Researching → Ready for Review → Review Pending → Approved → Active → Needs Review → Suspended → Archived / Rejected`. Categories may configure an approved subset.
- Transition guards run automatically: required fields + zero `blocker` issues + minimum source evidence before review; authorized non-self approval; explicit activation permission.
- Scheduled `review_due_at`, expired waiver or broken source automatically moves status to `Needs Review` and creates a `Notification`.
- Safety/legal/security flag may move to `Suspended` immediately.
- Restore requires permission and revalidation.

## Canonicalization, duplicate detection & controlled merge
1. **Deterministic canonicalization before matching:** trim/collapse spaces; lowercase email; E.164 phone (`+91...`); normalized URL (strip tracking params, scheme/host lowercase); uppercase stripped identifiers (GSTIN/PAN/HSN/SKU); unicode NFC normalization (safe for Devanagari/Hindi).
2. **Exact checks first** (e.g., `sha256`, `email`, `phone`, `identifier`). Fuzzy matching (blocking keys + similarity threshold configured per category) **only proposes candidates** — never silently auto-merges.
3. **Controlled merge flow:** side-by-side comparison → explicit **survivorship rule** per field (`verified_wins`, `newest_wins`, or `manual_pick`) → dependency impact preview → human approval → atomic `BatchOperation` merge.
4. **Post-merge safety:** old UUIDs and `public_ref` keys write to `AliasRedirect` so API links and searches resolve cleanly to the surviving record (HTTP `301`/canonical notice). Preserve source IDs, audit trail and snapshot for **unmerge recovery** within policy window.

## AI assistance
AI may propose extraction, tags, duplicate hints, conflicting-value flags and stale alerts with `CitationAnchor` evidence. Suggestions remain **untrusted drafts** until accepted by an authorized human.
