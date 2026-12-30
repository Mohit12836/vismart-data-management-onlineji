# 08 — Knowledge, Skills, Prompts, SOPs and AI Resources
This is a governed resource library. It stores reusable material for people and future AI runtimes. It does not dispatch agents, delegate work or execute workflows.

## Knowledge Base
Store reference articles, service/product information, research, FAQs, technical docs, policies and lessons. Each item has title (+ optional `i18n_content`), purpose, body, category, controlled tags, field-level sources, owner, status, `KnowledgeVersion`, classification and review due date.
Status: `Draft`, `In Review`, `Approved`, `Stale`, `Rejected`, `Archived`. Claims are not verified without evidence review.

## Skills Library
A Skill describes a reusable capability. Required fields: ID/name; purpose; use cases; trigger conditions; typed inputs and validation; output schema and quality criteria; procedure; linked knowledge; prompts; SOPs; tools/dependencies; permission scopes; safety constraints; examples/edge cases; test cases; owner/status/`SkillVersion`/changelog.
Lifecycle: `Draft → Review → Tested → Approved → Published → Deprecated`. Publication does not guarantee model execution quality; test in target runtime.
Portable format & safe external import rules: see [`docs/20-skill-md-import-standard.md`](20-skill-md-import-standard.md) and [`templates/skill-template/SKILL.md`](../templates/skill-template/SKILL.md).

## Prompt Library
Store name, purpose, category, prompt body, declared variables/types, required/optional flags, defaults, examples, expected output, constraints, model notes, tests, `PromptVersion` and approval. Use placeholders such as `{{business_name}}`, `{{task}}`, `{{location}}`, `{{language}}`, `{{output_format}}`, `{{source_material}}`. Automated secret/PII scanner blocks saving plaintext keys or private customer data inside reusable prompts.

## SOP / Playbooks
Keep separate from Skills and Prompts. SOP defines objective, scope, preconditions, inputs, numbered steps, decisions, quality checklist, exceptions, escalation, completion criteria, owner, `SOPVersion` and review date.

## Tool Registry
Store tool/vendor name, purpose, capabilities/actions, required scopes, input/output contract, limits, cost notes, status, docs URL and `secret_ref_id`. Never store plaintext tokens or passwords (auto-rejected on save). Runtime connections remain outside DMS.

## Version pinning & zero silent drift
- When a `Skill`, `SOP`, `ServicePlaybook` or `KnowledgeItem` moves to `Approved` / `Published`, its links to Prompts, Knowledge, SOPs, `MessageTemplate`, `Offer`, `BrandGuideline` and ToolReferences are recorded in `ResourcePin` pointing to **exact child versions**.
- Publishing a new child version (e.g., `Prompt v4`) **never silently mutates** an already-published parent (`Skill v2` stays pinned to `Prompt v3`).
- Instead, the system automatically raises a non-blocking **upgrade available** notification so an owner can review diffs, re-run tests and publish `Skill v3` intentionally.

## Templates, evaluations and dataset provenance
Store report/document/data-entry templates, examples, reference datasets and training resources. Every `EvaluationCase` and dataset must declare:
- `dataset_kind`: `synthetic` vs `real_sanitized`
- `license_or_rights` and approved usage scope
- `pii_scrubbed_by` confirmation before approval
- resource/version, input fixture, expected output/rubric, `CitationAnchor` references, pass criteria, safety checks and last result.

AI may draft; an authorized human reviews and approves before publication. No AI self-granting permissions or autonomous high-impact publication.
