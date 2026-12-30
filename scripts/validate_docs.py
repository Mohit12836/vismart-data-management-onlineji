#!/usr/bin/env python3
"""Zero-dependency specification validator for VISMART DMS docs.

Automatically prevents common documentation & governance mistakes:
1. Broken relative markdown links.
2. README.md missing any file in docs/*.md (or pointing to non-existent docs).
3. Duplicate, malformed, or status-missing FR-### requirements in docs/02.
4. Field-type drift between docs/02-functional-requirements.md and docs/07-categories-and-records.md.
5. Accidental plaintext API keys / tokens / private key headers.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ALLOWED_PRIORITIES = {"P0", "P1", "P2"}
ALLOWED_STATUSES = {
    "Proposed",
    "Approved",
    "In Development",
    "Implemented",
    "Deferred",
    "Deprecated",
}

LINK_RE = re.compile(r"\[[^\]]+\]\(([^)#]+)(?:#[^)]*)?\)")
FR_LINE_RE = re.compile(r"^- (FR-\d{3})\s*\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|\s*(.+)$")
FR_LOOSE_RE = re.compile(r"^- (FR-\d+)\b")
FIELD_KEY_RE = re.compile(r"^- `([a-z0-9_]+)`")
FIELD_BLOCK_RE = re.compile(
    r"<!-- field-types:start -->(.*?)<!-- field-types:end -->", re.DOTALL
)
SECRET_PATTERNS = [
    ("AWS Access Key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("GitHub Token", re.compile(r"\b(?:ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{30,}\b")),
    ("OpenAI/Stripe-like Secret", re.compile(r"\bsk-[A-Za-z0-9_-]{24,}\b")),
    ("Google API Key", re.compile(r"\bAIza[0-9A-Za-z\-_]{35}\b")),
    ("Private Key Header", re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----")),
]


def iter_markdown_files(root: Path) -> list[Path]:
    files: list[Path] = []
    for path in sorted(root.rglob("*.md")):
        if any(part.startswith(".") for part in path.relative_to(root).parts):
            continue
        files.append(path)
    return files


def extract_field_types(path: Path, errors: list[str]) -> list[str]:
    text = path.read_text(encoding="utf-8")
    match = FIELD_BLOCK_RE.search(text)
    if not match:
        errors.append(f"{path.relative_to(ROOT)}: missing field-types markers")
        return []
    keys: list[str] = []
    for line in match.group(1).splitlines():
        key_match = FIELD_KEY_RE.match(line.strip())
        if key_match:
            keys.append(key_match.group(1))
    if not keys:
        errors.append(f"{path.relative_to(ROOT)}: field-types block is empty")
    if len(keys) != len(set(keys)):
        errors.append(f"{path.relative_to(ROOT)}: duplicate field type keys found")
    return keys


def check_links_and_secrets(md_files: list[Path], errors: list[str]) -> None:
    for path in md_files:
        rel = path.relative_to(ROOT)
        text = path.read_text(encoding="utf-8")
        for line_no, line in enumerate(text.splitlines(), start=1):
            for match in LINK_RE.finditer(line):
                target = match.group(1).strip()
                if target.startswith(("http://", "https://", "mailto:", "conversation://")):
                    continue
                resolved = (path.parent / target).resolve()
                if not resolved.exists():
                    errors.append(f"{rel}:{line_no}: broken link -> {target}")
            for label, pattern in SECRET_PATTERNS:
                if pattern.search(line):
                    errors.append(f"{rel}:{line_no}: possible {label} detected")


def check_readme_index(errors: list[str]) -> None:
    readme = ROOT / "README.md"
    readme_text = readme.read_text(encoding="utf-8")
    docs_dir = ROOT / "docs"
    doc_files = sorted(p.name for p in docs_dir.glob("*.md"))
    for name in doc_files:
        if f"(docs/{name})" not in readme_text:
            errors.append(f"README.md: missing link to docs/{name}")


def check_requirements(errors: list[str]) -> int:
    req_path = ROOT / "docs" / "02-functional-requirements.md"
    text = req_path.read_text(encoding="utf-8")
    seen: dict[str, int] = {}
    count = 0
    for line_no, line in enumerate(text.splitlines(), start=1):
        if line.startswith("- FR-"):
            strict = FR_LINE_RE.match(line)
            if not strict:
                loose = FR_LOOSE_RE.match(line)
                fr_label = loose.group(1) if loose else line[:20]
                errors.append(
                    f"docs/02-functional-requirements.md:{line_no}: malformed requirement '{fr_label}' "
                    "(expected '- FR-### | P0/P1/P2 | Status | text')"
                )
                continue
            fr_id, priority, status, body = strict.groups()
            count += 1
            if fr_id in seen:
                errors.append(
                    f"docs/02-functional-requirements.md:{line_no}: duplicate {fr_id} "
                    f"(first seen on line {seen[fr_id]})"
                )
            else:
                seen[fr_id] = line_no
            if priority not in ALLOWED_PRIORITIES:
                errors.append(
                    f"docs/02-functional-requirements.md:{line_no}: invalid priority '{priority}' for {fr_id}"
                )
            if status not in ALLOWED_STATUSES:
                errors.append(
                    f"docs/02-functional-requirements.md:{line_no}: invalid status '{status}' for {fr_id}"
                )
            if len(body.strip()) < 10:
                errors.append(
                    f"docs/02-functional-requirements.md:{line_no}: requirement text too short for {fr_id}"
                )
    if count == 0:
        errors.append("docs/02-functional-requirements.md: no FR-### requirements found")
    return count


SKILL_NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
REQUIRED_SKILL_FRONTMATTER = (
    "name",
    "description",
    "dms_version",
    "status",
    "owner",
    "classification",
    "automation_tier",
)
REQUIRED_SKILL_SECTIONS = (
    "## Purpose & Scope",
    "## Inputs & Outputs",
    "## Procedure",
    "## Anti-Rationalization",
    "## Safety, Privacy & Guardrails",
    "## Red Flags",
    "## Verification Proof",
    "## Examples & Edge Cases",
    "## Changelog",
)


def check_skill_templates(errors: list[str]) -> int:
    templates_dir = ROOT / "templates"
    if not templates_dir.exists():
        return 0
    skill_files = sorted(templates_dir.rglob("SKILL.md"))
    for path in skill_files:
        rel = path.relative_to(ROOT)
        text = path.read_text(encoding="utf-8")
        if not text.startswith("---\n"):
            errors.append(f"{rel}: missing YAML frontmatter opening '---'")
            continue
        end = text.find("\n---\n", 4)
        if end == -1:
            errors.append(f"{rel}: missing YAML frontmatter closing '---'")
            continue
        fm_text = text[4:end]
        fm_keys: dict[str, str] = {}
        for line in fm_text.splitlines():
            if not line or line.startswith((" ", "\t", "#")):
                continue
            if ":" in line:
                k, v = line.split(":", 1)
                fm_keys[k.strip()] = v.strip().strip('"').strip("'")
        for req in REQUIRED_SKILL_FRONTMATTER:
            if not fm_keys.get(req):
                errors.append(f"{rel}: missing or empty frontmatter key '{req}'")
        name = fm_keys.get("name", "")
        if name and not SKILL_NAME_RE.match(name):
            errors.append(f"{rel}: invalid skill name '{name}' (must be lowercase-hyphen)")
        body = text[end + 5 :]
        for heading in REQUIRED_SKILL_SECTIONS:
            if heading not in body:
                errors.append(f"{rel}: missing required section '{heading}'")
    return len(skill_files)


def main() -> int:
    errors: list[str] = []
    md_files = iter_markdown_files(ROOT)
    check_links_and_secrets(md_files, errors)
    check_readme_index(errors)
    fr_count = check_requirements(errors)
    skill_count = check_skill_templates(errors)

    ft_02 = extract_field_types(ROOT / "docs" / "02-functional-requirements.md", errors)
    ft_07 = extract_field_types(ROOT / "docs" / "07-categories-and-records.md", errors)
    if ft_02 and ft_07 and ft_02 != ft_07:
        only_02 = sorted(set(ft_02) - set(ft_07))
        only_07 = sorted(set(ft_07) - set(ft_02))
        errors.append(
            f"Field-type drift between doc 02 and doc 07: only_in_02={only_02}, only_in_07={only_07}, "
            f"order_match={ft_02 == ft_07}"
        )

    if errors:
        print(f"VALIDATION FAILED ({len(errors)} issue(s)):")
        for err in errors:
            print(f"  - {err}")
        return 1

    print(
        f"OK: {len(md_files)} markdown files checked, {fr_count} FR IDs valid, "
        f"{len(ft_02)} canonical field types synchronized, {skill_count} SKILL.md template(s) valid, "
        f"0 broken links, 0 secret hits."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
