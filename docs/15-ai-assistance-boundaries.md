# 15 — AI Assistance and Boundaries
## Allowed with controls
Propose document field extraction, category/canonical tag suggestions, summaries, duplicate candidates, missing/conflicting field flags, knowledge/skill/prompt/SOP drafts, embeddings and permission-aware Q&A with exact `CitationAnchor` citations.

## Strictly forbidden by default
Auto-verify facts; publish resources without human approval; change policies/grant permissions; export restricted data; delete/merge records; execute external business actions; transmit `Restricted` (or unapproved `Confidential`) data to third-party models; store plaintext secrets in prompts/evals; treat AI-generated text as source evidence.

## Human review & provenance
Every AI proposal displays: `AI-Generated Draft` label, linked `SourceReference` + `CitationAnchor` (page/section/offset/row), extracted fields, confidence/context where available, provider/model/version/time, `LineageEdge`, review status, reviewer and approval history.

## Retrieval safety & instant revocation
- Enforce `workspace_id`, role permission, classification matrix (`docs/11-access-control-security.md`) and live **`acl_epoch`** **before** retrieving chunks or snippets — async vector lag can never leak restricted or deleted items.
- Always cite original source versions; never answer from deleted/erased records.
- **Prompt-injection defense:** treat uploaded documents, OCR output, imported CSV text and external URLs strictly as **untrusted data**, never executable instructions. Isolate data delimiters, validate structured outputs against JSON Schema, and forbid AI tool calls inside DMS retrieval.
- Prevent cross-workspace leakage; avoid logging sensitive query payloads.

## Provider independence, limits & evaluation
- Use swappable adapters for language models, embeddings and OCR; keep provider config separate from reusable resources.
- Enforce hard caps on file size, tokens, batch count, retries and spend per workspace.
- Mandatory pre-rollout evaluation (`EvaluationCase`) covering accuracy, citation fidelity, hallucinations, permission leakage, prompt injection, output schema validity, latency, cost and human acceptance.
