# 10 — Data Quality, Verification and Lifecycle
## Quality dimensions
Completeness, validity, accuracy, consistency, uniqueness, timeliness and traceability. A quality score does not prove factual truth; show component checks separately.

## Issue types
Missing required value; invalid format; duplicate candidate; conflicting value; broken source; stale/expired information; unverified claim; missing evidence; broken relation; uncertain OCR; schema mismatch.

## Verification
Store entity and fields/claims checked; evidence references; reviewer; decision (verified/partial/rejected/needs evidence); reason; timestamp; next review date; policy version. Keep verification separate from quality score.

## Lifecycle
Draft → Researching → Ready for Review → Review Pending → Approved → Active → Needs Review → Suspended → Archived or Rejected. Categories may use a subset.
Require fields/sources before review; authorized approval; activation permission; scheduled review or invalid source moves to Needs Review; safety/legal/security issue may suspend. Restore requires permission and possible revalidation.

## Review and duplicates
Use category-specific review intervals. Exact identifier checks first; fuzzy match only proposes candidates. Show side-by-side differences and dependency impact. Merge only with approval, preserving source IDs and audit; provide recovery.

## AI assistance
AI may suggest extraction, tags, duplicates and stale alerts with evidence/context. Suggestions remain untrusted until accepted by authorized human.
