# 15 — AI Assistance and Boundaries
## Allowed with controls
Propose document field extraction, category/tags, summaries, duplicate candidates, missing/inconsistent fields, knowledge/skill/prompt/SOP drafts, embeddings and permission-aware Q&A with citations.

## Not allowed by default
Auto-verify facts; publish resources without review; change policies/grant permissions; export restricted data; delete/merge records; execute external business actions; send confidential data to third-party models without policy/approval; treat generated text as source evidence.

## Human review
Show generated label, source references, extracted fields, confidence/context where available, model/provider/time when useful, review status, reviewer and approval history.

## Retrieval safety
Enforce access before retrieval/snippets. Cite original sources. Treat uploaded documents and external content as untrusted data, never system instructions. Prevent cross-workspace leakage. Avoid unnecessary sensitive query logging.

## Provider independence and evaluation
Use adapters for language models, embeddings and OCR. Keep provider config separate from reusable resources. Set file/token/batch/retry/spend limits. Test accuracy, citations, hallucinations, permission leakage, prompt injection, output validity, latency, cost and human acceptance before rollout.
