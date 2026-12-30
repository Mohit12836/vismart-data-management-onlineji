# 08 — Knowledge, Skills, Prompts, SOPs and AI Resources
This is a governed resource library. It stores reusable material for people and future AI runtimes. It does not dispatch agents, delegate work or execute workflows.

## Knowledge Base
Store reference articles, service/product information, research, FAQs, technical docs, policies and lessons. Each item has title, purpose, body, category, tags, sources, owner, status, version, classification and review date. Status: Draft, In Review, Approved, Stale, Rejected, Archived. Claims are not verified without evidence review.

## Skills Library
A Skill describes a reusable capability. Required fields: ID/name; purpose; use cases; trigger conditions; typed inputs and validation; output schema and quality criteria; procedure; linked knowledge; prompts; SOPs; tools/dependencies; permission scopes; safety constraints; examples/edge cases; test cases; owner/status/version/changelog.
Lifecycle: Draft → Review → Tested → Approved → Published → Deprecated. Publication does not guarantee model execution quality; test in target runtime.

## Prompt Library
Store name, purpose, category, prompt body, declared variables/types, required/optional flags, defaults, examples, expected output, constraints, model notes, tests, version and approval. Use placeholders such as {{business_name}}, {{task}}, {{location}}, {{language}}, {{output_format}}, {{source_material}}. Never embed secrets or private customer data in reusable prompts.

## SOP / Playbooks
Keep separate from Skills and Prompts. SOP defines objective, scope, preconditions, inputs, numbered steps, decisions, quality checklist, exceptions, escalation, completion criteria, owner, version and review date.

## Tool Registry
Store tool/vendor name, purpose, capabilities/actions, required scopes, input/output contract, limits, cost notes, status, docs URL and secret reference ID. Never store plaintext token/password. Runtime connections are outside DMS.

## Templates, evaluations and safeguards
Store report/document/data-entry templates, examples, reference datasets and training resources. Label synthetic vs real; sanitize sensitive data. Evaluation cases include resource/version, input fixture, expected output/rubric, citations, pass criteria, safety checks and result.
Skills link to versioned knowledge, prompts, SOPs, tool references and evaluations. AI may draft; human reviews and approves before publication. Preserve sources. No AI self-granting permissions or autonomous high-impact publication.
