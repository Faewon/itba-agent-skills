#!/usr/bin/env python3
"""
Validate all Agent Skills in skills/en/ and skills/vi/ against the 5-Component
Self-Contained agentskills.io Standard:
  1. SKILL.md   (valid frontmatter: name, description, license, compatibility, metadata;
                 <= 500 lines; Anti-Patterns guardrails; valid relative ./ links)
  2. scripts/   (>= 1 standalone Python validator compiling cleanly & supporting --help)
  3. references/(>= 1 .md doc/guide/example, 1-level deep only)
  4. assets/    (>= 1 static config/schema file; any .json must parse cleanly)
  5. templates/ (>= 1 boilerplate/output template file)
  6. Strict EN <-> VI parity across skill names, scripts/, assets/, and templates/.
"""

from __future__ import annotations

import json
import py_compile
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS_ROOT = ROOT / "skills"
LANGS = ("en", "vi", "zh", "ja")

NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
LINK_RE = re.compile(r"\[[^\]]+\]\((\./[^)#]+)\)")


def parse_frontmatter(text: str) -> tuple[dict[str, object], str] | tuple[None, str]:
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

    data: dict[str, object] = {}
    current_key: str | None = None
    mode: str | None = None
    scalar_buf: list[str] = []
    map_buf: dict[str, str] = {}

    def flush():
        nonlocal current_key, mode, scalar_buf, map_buf
        if current_key is not None:
            if mode == "scalar":
                data[current_key] = " ".join(s.strip() for s in scalar_buf).strip()
            elif mode == "map":
                data[current_key] = dict(map_buf)
        current_key = None
        mode = None
        scalar_buf = []
        map_buf = {}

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
                mode = "scalar"
                scalar_buf = []
            elif val == "":
                current_key = key
                mode = "map"
                map_buf = {}
            else:
                data[key] = val.strip('"').strip("'")
        elif current_key is not None:
            if mode == "scalar":
                scalar_buf.append(raw)
            elif mode == "map" and ":" in raw:
                sub_k, sub_v = raw.strip().split(":", 1)
                map_buf[sub_k.strip()] = sub_v.strip().strip('"').strip("'")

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
        return [str(body)]

    name = str(fm.get("name", ""))
    desc = str(fm.get("description", ""))
    lic = str(fm.get("license", ""))
    compat = str(fm.get("compatibility", ""))
    meta = fm.get("metadata")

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

    if not lic:
        errors.append("Missing frontmatter field: 'license'.")
    if not compat:
        errors.append("Missing frontmatter field: 'compatibility'.")
    if not isinstance(meta, dict) or not meta.get("version") or not meta.get("category"):
        errors.append("Missing or incomplete frontmatter 'metadata' block (requires version & category).")

    if "anti-patterns" not in body.lower():
        errors.append("Missing 'Anti-Patterns' guardrails section in SKILL.md.")

    for rel_link in LINK_RE.findall(body):
        target = (skill_dir / rel_link).resolve()
        if not target.exists():
            errors.append(f"Broken relative link in SKILL.md: '{rel_link}'.")

    # Component 2: scripts/ (>=1 standalone Python script compiling cleanly & supporting --help)
    scripts_dir = skill_dir / "scripts"
    if not scripts_dir.is_dir():
        errors.append("Missing required 'scripts/' directory.")
    else:
        py_files = sorted(p for p in scripts_dir.iterdir() if p.is_file() and p.suffix == ".py")
        if not py_files:
            errors.append("'scripts/' must contain at least one Python validator/helper script.")
        for py_file in py_files:
            try:
                py_compile.compile(str(py_file), doraise=True)
            except py_compile.PyCompileError as exc:
                errors.append(f"Syntax error in {py_file.name}: {exc.msg}")
                continue
            proc = subprocess.run(
                [sys.executable, str(py_file), "--help"],
                capture_output=True,
                text=True,
                timeout=10,
            )
            if proc.returncode != 0:
                errors.append(
                    f"Script '{py_file.name} --help' failed with exit code {proc.returncode}: {proc.stderr.strip()}"
                )

    # Component 3: references/ (1-level deep, >=1 .md file)
    refs_dir = skill_dir / "references"
    if not refs_dir.is_dir():
        errors.append("Missing required 'references/' directory.")
    else:
        ref_files = [p for p in refs_dir.iterdir() if p.is_file() and p.suffix == ".md"]
        nested_dirs = [p for p in refs_dir.iterdir() if p.is_dir() and not p.name.startswith("__")]
        if not ref_files:
            errors.append("'references/' must contain at least one .md reference file.")
        if nested_dirs:
            errors.append("'references/' must remain 1-level deep (no nested subdirectories).")

    # Component 4: assets/ (>=1 static config/schema file; valid JSON if .json)
    assets_dir = skill_dir / "assets"
    if not assets_dir.is_dir():
        errors.append("Missing required 'assets/' directory.")
    else:
        asset_files = [p for p in assets_dir.iterdir() if p.is_file()]
        if not asset_files:
            errors.append("'assets/' must contain at least one static file or config.")
        for af in asset_files:
            if af.suffix.lower() == ".json":
                try:
                    json.loads(af.read_text(encoding="utf-8"))
                except json.JSONDecodeError as exc:
                    errors.append(f"Invalid JSON in assets/{af.name}: {exc}")

    # Component 5: templates/ (>=1 boilerplate/output template file)
    templates_dir = skill_dir / "templates"
    if not templates_dir.is_dir():
        errors.append("Missing required 'templates/' directory.")
    else:
        template_files = [p for p in templates_dir.iterdir() if p.is_file()]
        if not template_files:
            errors.append("'templates/' must contain at least one boilerplate or output template file.")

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

    # Parity check across all 4 languages:
    # - 'en' is the canonical superset (may contain EN-first skills pending localization)
    # - No localized edition (vi, zh, ja) may contain orphan skills missing in 'en'
    # - All localized editions (vi, zh, ja) must match each other on core shared skills
    # - All shared skills must maintain 100% filename parity in scripts/, assets/, templates/
    base_lang = LANGS[0]
    base_set = lang_skill_sets.get(base_lang, set())
    localized_langs = LANGS[1:]
    parity_errors = 0

    for other in localized_langs:
        other_set = lang_skill_sets.get(other, set())
        extra_in_other = sorted(other_set - base_set)
        if extra_in_other:
            parity_errors += len(extra_in_other)
            total_errors += len(extra_in_other)
            print(f"[FAIL] Parity mismatch — extra in skills/{other}/ vs {base_lang}: {', '.join(extra_in_other)}")

    ref_loc = localized_langs[0]
    ref_loc_set = lang_skill_sets.get(ref_loc, set())
    for other in localized_langs[1:]:
        other_set = lang_skill_sets.get(other, set())
        if other_set != ref_loc_set:
            diff = sorted(ref_loc_set ^ other_set)
            parity_errors += len(diff)
            total_errors += len(diff)
            print(f"[FAIL] Localized parity mismatch between {ref_loc} and {other}: {', '.join(diff)}")

    shared_skills = sorted(set.intersection(*(lang_skill_sets[l] for l in LANGS if l in lang_skill_sets)))
    en_only = sorted(base_set - set(shared_skills))
    if en_only:
        print(f"[INFO] EN-first skills (pending VI/ZH/JA localization): {', '.join(en_only)}")

    structural_mismatches = 0
    for sname in shared_skills:
        for sub in ("scripts", "assets", "templates"):
            base_sub = SKILLS_ROOT / base_lang / sname / sub
            base_files = {p.name for p in base_sub.iterdir() if p.is_file()} if base_sub.is_dir() else set()
            for other in localized_langs:
                other_sub = SKILLS_ROOT / other / sname / sub
                other_files = {p.name for p in other_sub.iterdir() if p.is_file()} if other_sub.is_dir() else set()
                if base_files != other_files:
                    structural_mismatches += 1
                    total_errors += 1
                    print(
                        f"[FAIL] Structural parity mismatch in '{sname}/{sub}': {base_lang}={sorted(base_files)} vs {other}={sorted(other_files)}"
                    )

    if parity_errors == 0 and structural_mismatches == 0:
        if en_only:
            print(
                f"[PASS] EN/VI/ZH/JA 5-component parity ({len(shared_skills)} shared skills x {len(LANGS)} languages + {len(en_only)} EN-first = {total_checked} packages)"
            )
        else:
            print(f"[PASS] EN/VI/ZH/JA 5-component parity ({len(shared_skills)} skills x {len(LANGS)} languages matched)")

    print(f"\nChecked {total_checked} skills across {', '.join(LANGS)} | Errors: {total_errors}")
    return 1 if total_errors else 0


if __name__ == "__main__":
    sys.exit(main())
