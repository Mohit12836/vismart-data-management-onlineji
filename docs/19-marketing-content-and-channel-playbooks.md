# 19 — Marketing, Content and Channel Playbooks (Library & Contracts Only)
> **Strict Boundary:** This module stores **governed reference data, approved content, communication policies, service playbooks and integration contracts** inside VISMART DMS. It does **NOT** send WhatsApp messages, place AI calls, publish to Facebook, calculate customer invoices, run ERP workflows, track live customer leads/orders or store live OTPs. Separate external apps execute those actions by reading approved versions via `/api/v1`.

## 1. Marketing & Content Library (replacing messy Google Drive folders)
Organize reusable marketing material with clear ownership, versions, expiry and channel specs:
- **Campaign:** objective, target audience/region/locale (`hi-IN`, `en-IN`), start/end dates, linked `Offer` & `ContentAsset` versions, owner, status (`Draft`, `In Review`, `Approved`, `Active`, `Expired`, `Archived`).
- **Offer:** linked service reference, exact approved pricing/discount terms (`currency`, never float), eligibility, exclusions, `valid_from` / `valid_to`, mandatory disclaimer and approved `SourceReference`. **Expired offers automatically flip to `Expired`** so external tools can never advertise outdated pricing or terms.
- **ContentAsset / ContentAssetVersion:** reusable post copy, caption, reel/video script, banner/creative (`EntityFileLink`), hashtags, CTA, platform specs (Facebook, Instagram, WhatsApp Status, YouTube, web), `i18n_content`, `license_or_rights`, classification, approval state and changelog.
- **BrandGuideline:** approved tone of voice, greeting/closing style, forbidden claims/promises, visual standards and approved terminology (per language).
- **Automated hygiene:** duplicate asset check (SHA-256), expired-offer warning, broken creative link check and secret/PII scan before approval.

## 2. Service Delivery Playbook (`ServicePlaybook`)
The single approved rulebook that **humans, teams and future AI runtimes** read for every service — so no one improvises or ruins customer trust:
1. **Overview & scope:** linked service record, supported languages/regions, `automation_tier` (see §4) and owner.
2. **Intake & conversation guide:** ordered discovery questions, approved tone, FAQ links and mandatory disclaimers.
3. **Document checklist:** exact required vs optional documents, allowed file formats, sample instructions and clear "how to share safely" message.
4. **Payment milestone rules (metadata only):** when fees are requested/released, refund/cancellation policy summary, receipt expectation and approval role. *(Actual billing/payment execution belongs in Finance/ERP.)*
5. **OTP readiness & zero-storage rules:**
   - Pre-OTP notice template explaining *why*, *which official step*, and *when* an OTP will arrive so the customer stays ready.
   - Retry cap, timeout and immediate human handoff if OTP fails or customer seems hesitant.
   - **Hard security rule:** **OTP values MUST NEVER be requested blindly, logged, copied into prompts/notes, or stored anywhere in DMS** (`Record`, `Document`, `AuditEvent`, `SourceReference`, backups or search indexes).
6. **Update & follow-up schedule:** trigger event, expected status message template, wait interval, maximum reminder count and explicit stop conditions (e.g., customer opted out, completed, or handed to human).
7. **Exceptions & human handoff triggers:** mandatory escalation rules for complaints, refunds, legal threats, unclear requests, out-of-policy pricing, refusal/cancellation requests, or low confidence.
8. **Version pinning:** published `ServicePlaybookVersion` pins exact `MessageTemplate`, `KnowledgeItem`, `Offer`, `BrandGuideline` and `SOP` versions via `ResourcePin` so approved customer scripts never silently drift.

## 3. Communication Policies & Safety Guardrails (`CommunicationPolicy`)
Every external channel integration reads these approved rules before sending or calling:
- **Quiet Hours (default IST example, owner-approved in Phase 0):** e.g., promotional calls/messages blocked during `21:00–09:00` local time (`Asia/Kolkata`); define separately whether critical transactional updates are allowed or queued until morning.
- **No-Guess & No-Refusal Guardrails:**
  - If an answer is not backed by an approved DMS record/FAQ → **do not guess**; politely hand off to a human.
  - Never cancel a job, reject a customer or promise unapproved pricing/timelines without human approval.
- **Approved Templates Only (`MessageTemplate`):** WhatsApp/SMS/Email/AI-call scripts with declared `{{variables}}`, language, channel approval status (e.g., Meta template ID metadata), review date and `Version`. Zero unapproved freeform claims for regulated/pricing messages.
- **Frequency caps & opt-out metadata:** max follow-ups per day/week, mandatory `STOP`/DND opt-out respect rule, AI-caller disclosure wording (when AI calling is enabled) and consent notes.

## 4. Gradual Rollout: Manual → Automatic (`automation_tier`)
Configured per service and per channel so mistakes stay near zero; **moving up a tier always requires owner approval**:

| Tier | Value | What humans do | What automation/external tools do |
|---|---|---|---|
| **Stage 1** | `manual_only` | Talk, call, send messages, verify docs, handle OTP & payments | Serve approved scripts, pricing, checklists, offers & content from DMS |
| **Stage 2** | `copilot_draft` | Review and click **Send/Approve** on every customer message | Draft replies, pick templates, prepare checklists & schedule reminder prompts |
| **Stage 3** | `safe_auto` | Handle complaints, refunds, refusals, exceptions, sensitive OTP failures & new offers | Auto-send approved FAQs, doc reminders, status updates, pre-OTP readiness alerts & quiet-hours-safe follow-ups |
| **Stage 4** | `connected_ecosystem` | Approve rules/offers/playbooks & monitor daily exception dashboard | Connected WhatsApp, AI Calling, Facebook, Calculator, ERP & Task Manager read DMS APIs end-to-end |

## 5. External Tool Integration Blueprint (API metadata only)
Tools are registered in `ToolReference` (never plaintext API keys/tokens) and connect later via `/api/v1`:

| External Tool (separate product) | Reads from DMS (`/api/v1`) | Safe rules / events back (never raw OTPs) |
|---|---|---|
| **WhatsApp Business** | Approved `MessageTemplate`, `ServicePlaybook`, `Offer`, `CommunicationPolicy` (quiet hours) | Template delivery status / handoff-requested webhook metadata |
| **AI Calling** | Approved call scripts, FAQ/Knowledge, `BrandGuideline`, quiet hours, escalation rules | Call outcome summary & human-handoff alert (no secrets/OTPs) |
| **Facebook / Social Publishing** | Approved `Campaign`, active `Offer`, `ContentAsset` (media + caption + hashtags) | Published post ID / schedule status reference |
| **Quote / Fee Calculator** | Active pricing references, `Offer` validity, payment milestone rules | Quote reference link only (billing stays in ERP) |
| **ERP / Finance** | Service/Vendor/Pricing references, `RetentionPolicy` | Read-only catalog sync; financial ledgers remain in ERP |
| **Task Management** | `ServicePlaybook` steps, checklists, follow-up intervals & handoff triggers | High-level playbook-version adoption metrics |

## 6. Automated checks for this module
- Expired `Offer` / `Campaign` automatically excluded from active API endpoints (`/offers/active`).
- Unapproved or unpinned `MessageTemplate` / `ServicePlaybook` cannot be served to `safe_auto` / `connected_ecosystem` consumers.
- Automated scanner blocks plaintext API keys, tokens, private customer data and OTP-like secret payloads in templates, playbooks and prompts.
- Every rule/template/offer edit logs a non-PII `AuditEvent` and keeps previous versions immutable.
