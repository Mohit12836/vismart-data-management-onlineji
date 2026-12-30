# 11 — Access Control, Security and Privacy
## Principals and roles
Principals: human users; `ServiceAccount`; future `AIPrincipal` with named owner/policy; monitored break-glass administrator.
Suggested roles: Owner; System Administrator; Data Administrator; Data Manager; Data Entry Operator; Researcher; Verifier; Reviewer; Read-only User; Service Account. Roles are templates; **permission + scope + classification** determine actual access.

## Actions and scopes
Actions: `view`, `create`, `edit`, `submit_for_review`, `verify`, `approve`, `assign`, `export`, `archive`, `restore`, `delete`, `merge`, `manage_schema`, `manage_tags`, `manage_users`, `manage_roles`, `manage_policies`, `manage_settings`, `manage_secret_reference`, `manage_legal_hold`, `manage_privacy_dsr`, `view_audit`.
Scopes: `workspace`, `module`, `category`, `record`, `field`, `document`, `action` and future time-bound task scope.

## Policy and separation of duties
- **Default deny.** Every request evaluates `principal × action × resource × scope × classification × context`. Security-relevant denials are logged.
- No self-approval for sensitive submissions, merges, schema drops or `QualityWaiver` exceptions.
- Verifier cannot silently rewrite source evidence.
- Service accounts cannot grant roles, change policies or place/release legal holds.
- Future AI principals cannot elevate themselves, widen scopes or approve high-impact actions.
- Ordinary admins cannot edit/delete audit logs or override WORM backups.

## Classification Enforcement Matrix
Every record, field and document defaults to `Internal` unless explicitly classified otherwise.

| Control | `Public` | `Internal` | `Confidential` | `Restricted` |
|---|---|---|---|---|
| Default access | Authenticated (or explicit public API) | Workspace role-based | Explicit category/record grant | Named-user/role grant + justification |
| MFA required | Standard | Recommended (required for admins) | Required | Required (step-up on view/export) |
| Encryption in transit / at rest | TLS / AES-256 | TLS / AES-256 | TLS / AES-256 | TLS / AES-256 (+ optional envelope key) |
| Preview / copy | Allowed | Allowed | Watermarked preview recommended | Masked by default; view audited |
| Bulk export | Allowed (rate-limited) | Permission required | Approval + expiry link + masked defaults | Blocked by default; Owner approval + audit |
| Search & snippet indexing | Full permitted | Permission-filtered | Permission-filtered; no snippet cache | Metadata-only unless explicitly allowed |
| Third-party AI / external LLM | Allowed (policy check) | Only approved enterprise providers | Explicitly opt-in + DLP redaction | **Forbidden** unless owner signs policy |
| Logs & audit diffs | Safe summary | Safe summary | Masked field names only | Masked + redacted (zero values in logs) |
| Download link TTL | 15 min | 10 min | 5 min | 60 sec (single-use preferred) |

## Sensitive actions & temporary access
Bulk export/delete/merge; role/permission changes; secret-reference rotation; retention/legal-hold changes; disabling security; production migrations; restricted access require elevated access and human approval.
Future temporary access: exact records/actions, expiry, reason, approver, auto-revocation, no self-extension and full audit.

## Privacy & Personal Data Governance (DPDP Act India / GDPR readiness)
- **PII tagging:** mark PII fields (`name`, `email`, `phone`, `address`, `government_id`, etc.) with `pii_flag = true` and `pii_type` in `FieldDefinition`.
- **Consent & purpose:** record purpose and legal basis when storing personal data; never collect unneeded fields.
- **DSR / DSAR workflow (`PrivacyRequest`):** track `access`, `correction`, `erasure` and `consent_withdrawal` requests with due dates and owner verification.
- **Multi-layer erasure propagation:** when an erasure request is approved (and no `LegalHold` applies), automated orchestrator clears/anonymizes personal data across **all 7 layers**:
  1. Primary DB records & version snapshots (anonymize or purge per legal requirement)
  2. Object storage files (soft → hard delete)
  3. Derived OCR/extracted text
  4. Search indexes
  5. Vector embeddings (`EmbeddingRecord`)
  6. Temporary/pending exports
  7. Backups — **never rewrite immutable backups**; use retention expiry or per-subject **crypto-shredding** keys and record tombstone suppression so a backup restore automatically re-applies completed erasures!
- **Audit-log PII paradox solved:** `AuditEvent.safe_diff_json` uses an **explicit non-PII allowlist** (records *which* field key changed, hash/length or status transition — never raw PII values). Therefore audit remains append-only **and** privacy-compliant.

## Baseline controls & emergency response
MFA for owner/admin; secure password hashing (if built-in auth chosen — see Open Decision #2); session revocation; TLS; encryption at rest; secret manager; CSRF/rate limits; input validation; safe uploads; dependency & secret scanning; incident runbook. Emergency controls instantly revoke sessions, suspend compromised identities and bump `acl_epoch` to cut off search/vector visibility.
