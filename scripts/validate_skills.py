#!/usr/bin/env python3
"""
Validate all Agent Skills in skills/en/ and skills/vi/ against the agentskills.io
specification, Progressive Disclosure rules, internal relative links, Anti-Patterns
guardrails, and EN <-> VI skill parity.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS_ROOT = ROOT / "skills"
LANGS = ("en", "vi")

NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
LINK_RE = re.compile(r"\[[^\]]+\]\((\./[^)]+)\)")


def parse_frontmatter(text: str) -> tuple[dict[str, str], str] | tuple[None, str]:
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None, "Missing opening '---' YAML frontmatter delimiter."

    end_idx = None
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            end_idx = i
            break
    if end_idx is None:
        return None, "Missing closing '---' YAML frontmatter delimiter."

    fm_lines = lines[1:end_idx]
    body = "\n".join(lines[end_idx + 1 :])

    data: dict[str, str] = {}
    current_key: str | None = None
    multiline_buf: list[str] = []

    def flush():
        nonlocal current_key, multiline_buf
        if current_key is not None:
            data[current_key] = " ".join(s.strip() for s in multiline_buf).strip()
        current_key = None
        multiline_buf = []

    for raw in fm_lines:
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        if not raw.startswith((" ", "\t")) and ":" in raw:
            flush()
            key, val = raw.split(":", 1)
            key = key.strip()
            val = val.strip()
            if val in (">-", ">", "|", "|-"):
                current_key = key
                multiline_buf = []
            else:
                data[key] = val.strip('"').strip("'")
        elif current_key is not None:
            multiline_buf.append(raw)

    flush()
    return data, body


def validate_skill(skill_dir: Path) -> list[str]:
    errors: list[str] = []
    skill_md = skill_dir / "SKILL.md"
    if not skill_md.exists():
        return [f"Missing required SKILL.md in {skill_dir}"]

    content = skill_md.read_text(encoding="utf-8")
    line_count = len(content.splitlines())
    if line_count > 500:
        errors.append(
            f"SKILL.md has {line_count} lines (exceeds 500-line Progressive Disclosure limit)."
        )

    fm, body = parse_frontmatter(content)
    if fm is None:
        return [body]

    name = fm.get("name", "")
    desc = fm.get("description", "")

    if not name:
        errors.append("Missing required frontmatter field: 'name'.")
    else:
        if name != skill_dir.name:
            errors.append(f"Frontmatter name '{name}' does not match folder '{skill_dir.name}'.")
        if len(name) > 64:
            errors.append(f"Frontmatter name exceeds 64 chars ({len(name)}).")
        if not NAME_RE.match(name):
            errors.append(f"Frontmatter name '{name}' must be lowercase hyphenated.")

    if not desc:
        errors.append("Missing required frontmatter field: 'description'.")
    else:
        if len(desc) > 1024:
            errors.append(f"Description exceeds 1024 chars ({len(desc)}).")
        if len(desc) < 40:
            errors.append("Description is too short (<40 chars); include both what and when to trigger.")

    if "anti-patterns" not in body.lower():
        errors.append("Missing 'Anti-Patterns' guardrails section in SKILL.md.")

    for rel_link in LINK_RE.findall(body):
        target = (skill_dir / rel_link).resolve()
        if not target.exists():
            errors.append(f"Broken relative link in SKILL.md: '{rel_link}'.")

    return errors


def main() -> int:
    total_errors = 0
    total_checked = 0
    lang_skill_sets: dict[str, set[str]] = {}

    for lang in LANGS:
        lang_dir = SKILLS_ROOT / lang
        if not lang_dir.exists():
            print(f"[FAIL] Missing language directory: skills/{lang}/")
            total_errors += 1
            lang_skill_sets[lang] = set()
            continue

        skill_dirs = sorted(p for p in lang_dir.iterdir() if p.is_dir())
        lang_skill_sets[lang] = {p.name for p in skill_dirs}

        for sdir in skill_dirs:
            total_checked += 1
            errs = validate_skill(sdir)
            if errs:
                total_errors += len(errs)
                print(f"[FAIL] {lang}/{sdir.name}")
                for e in errs:
                    print(f"   - {e}")
            else:
                print(f"[PASS] {lang}/{sdir.name}")

    # Parity check between en and vi
    only_en = sorted(lang_skill_sets["en"] - lang_skill_sets["vi"])
    only_vi = sorted(lang_skill_sets["vi"] - lang_skill_sets["en"])
    if only_en:
        total_errors += len(only_en)
        print(f"[FAIL] Parity mismatch — missing in skills/vi/: {', '.join(only_en)}")
    if only_vi:
        total_errors += len(only_vi)
        print(f"[FAIL] Parity mismatch — missing in skills/en/: {', '.join(only_vi)}")
    if not only_en and not only_vi:
        print(f"[PASS] EN <-> VI parity ({len(lang_skill_sets['en'])} skills matched)")

    print(f"\nChecked {total_checked} skills across {', '.join(LANGS)} | Errors: {total_errors}")
    return 1 if total_errors else 0


if __name__ == "__main__":
    sys.exit(main())
