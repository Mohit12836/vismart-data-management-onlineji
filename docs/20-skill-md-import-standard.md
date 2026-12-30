# 20 — `SKILL.md` Template and Safe Import Standard
This standard makes VISMART DMS **Skills Library** compatible with the open `SKILL.md` format used by Claude Code, Antigravity, Codex, Gemini CLI, Cursor and GitHub Copilot — while keeping strict DMS governance, version pinning and supply-chain safety.

Reference template: [`templates/skill-template/SKILL.md`](../templates/skill-template/SKILL.md)

## 1. Design principles (borrowed from proven engineering repos)
- **Portable core:** `name` + `description` YAML frontmatter works directly across AI coding agents (`anthropics/skills` pattern).
- **Align before building:** clarify inputs, scope and exclusions upfront (`mattpocock/skills` pattern).
- **Process, not prose:** step-by-step workflow with explicit exit gates (`obra/superpowers` pattern).
- **No shortcuts & proof required:** include an **Anti-Rationalization table** and mandatory **Verification Proof** before declaring work done (`addyosmani/agent-skills` pattern).
- **Progressive disclosure:** keep `SKILL.md` concise and link large checklists/references instead of bloating context.

## 2. How `SKILL.md` maps to VISMART DMS entities
| `SKILL.md` part | VISMART DMS entity / field |
|---|---|
| `name` | `Skill.slug` (immutable lowercase-hyphen ID) |
| `description` | `Skill.purpose` + `Skill.triggers` |
| `dms_version` | `SkillVersion` |
| `status` | `Skill.status` (always `Draft` on import) |
| `owner`, `classification` | Governance owner & 4-level matrix (`docs/11-access-control-security.md`) |
| `automation_tier` | Rollout stage (`manual_only` → `connected_ecosystem`) |
| `source_repo`, `pinned_commit_sha`, `license` | `SourceReference` (immutable provenance & legal rights) |
| `linked_resources` | `ResourcePin` (pins exact versions of Knowledge, Prompts, SOPs, Tools) |
| *Examples & Verification Proof* | `EvaluationCase` acceptance checks |

## 3. Safe Import Checklist (Supply-Chain Protection)
Because public skill directories can contain malicious or hijacked entries, **never blindly import or auto-run external skills**:
1. **Verify publisher:** prefer official vendors or well-known maintainers with transparent source history.
2. **Pin exact commit SHA:** record full `pinned_commit_sha` and `source_repo` — never track floating `main` for approved skills.
3. **Read every file first:** inspect `SKILL.md` and **every bundled script** line-by-line before importing. Reject obfuscated code, unexpected network calls, shell downloads or credential access.
4. **Check license:** confirm commercial/internal reuse permission (e.g., `MIT`, `Apache-2.0`) and preserve attribution notices.
5. **Scan automatically:** run secret, PII, OTP-value and prompt-injection checks (blocking plaintext tokens or hidden override instructions).
6. **Import as `Draft` only:** external skills **always enter as `Draft`**, never `Published`.
7. **Test in isolation:** execute `EvaluationCase` checks before human approval and publication.
8. **Avoid overlap conflicts:** keep **one primary skill per workflow** — do not activate two competing TDD/planning/review packs at the same time.

## 4. Required frontmatter & sections
Every `SKILL.md` stored in DMS or under `templates/` must include:
- Frontmatter: `name` (`^[a-z0-9]+(?:-[a-z0-9]+)*$`), `description`, `dms_version`, `status`, `owner`, `classification`, `automation_tier`.
- Sections: `Purpose & Scope`, `Inputs & Outputs`, `Procedure`, `Anti-Rationalization`, `Safety, Privacy & Guardrails`, `Red Flags`, `Verification Proof`, `Examples & Edge Cases`, `Changelog`.

`scripts/validate_docs.py` automatically checks `templates/skill-template/SKILL.md` against these rules on every run and in GitHub Actions.
