#!/usr/bin/env python3
"""
Single-Source-of-Truth Synchronizer for Multilingual ITBA Agent Skills.

Canonical sources:
  1. skill.json          -> version, license
  2. skills/en/<skill>/  -> compatibility, metadata (author, category, sdlc_phase),
                            and all validator scripts (scripts/*.py)

Synchronizes all 4 language editions (en, vi, zh, ja — 124 packages) from these
canonical sources so version bumps, metadata updates, and validator script fixes
never drift across languages.

Usage:
  python3 scripts/sync_skills.py          # Apply sync in place
  python3 scripts/sync_skills.py --check  # Verify zero drift (exit 1 if out of sync)
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS_ROOT = ROOT / "skills"
LANGS = ("en", "vi", "zh", "ja")
TARGET_LANGS = ("vi", "zh", "ja")

FM_RE = re.compile(r"^---\n(.*?)\n---\n", re.S)


def load_manifest() -> tuple[str, str]:
    manifest = json.loads((ROOT / "skill.json").read_text(encoding="utf-8"))
    version = str(manifest.get("version", "1.1.0")).strip().strip('"').strip("'")
    license_id = str(manifest.get("license", "MIT")).strip()
    return version, license_id


def extract_field(fm: str, key: str) -> str:
    m = re.search(rf"^{re.escape(key)}:\s*(.+)$", fm, re.M)
    if not m:
        return ""
    return m.group(1).strip().strip('"').strip("'").replace('\\"', "")


def extract_meta_field(fm: str, key: str) -> str:
    m = re.search(rf"^\s+{re.escape(key)}:\s*(.+)$", fm, re.M)
    if not m:
        return ""
    return m.group(1).strip().strip('"').strip("'").replace('\\"', "")


def sync_frontmatter(
    text: str,
    *,
    version: str,
    license_id: str,
    compatibility: str,
    author: str,
    category: str,
    sdlc_phase: str,
) -> str:
    m = FM_RE.match(text)
    if not m:
        return text

    fm = m.group(1)
    body = text[m.end() :]

    def replace_line(block: str, pattern: str, replacement: str) -> str:
        return re.sub(pattern, replacement, block, count=1, flags=re.M)

    if license_id:
        fm = replace_line(fm, r"^license:\s*.*$", f"license: {license_id}")
    if compatibility:
        fm = replace_line(fm, r"^compatibility:\s*.*$", f"compatibility: {compatibility}")
    if author:
        fm = replace_line(fm, r"^(\s+)author:\s*.*$", rf"\g<1>author: {author}")
    if version:
        fm = replace_line(fm, r"^(\s+)version:\s*.*$", rf'\g<1>version: "{version}"')
    if category:
        fm = replace_line(fm, r"^(\s+)category:\s*.*$", rf"\g<1>category: {category}")
    if sdlc_phase:
        fm = replace_line(fm, r"^(\s+)sdlc_phase:\s*.*$", rf"\g<1>sdlc_phase: {sdlc_phase}")

    return f"---\n{fm}\n---\n{body}"


def run_sync(check_only: bool = False) -> tuple[int, int, list[str]]:
    version, license_id = load_manifest()
    en_root = SKILLS_ROOT / "en"
    en_skills = sorted(p.name for p in en_root.iterdir() if p.is_dir())

    fm_changed = 0
    scripts_changed = 0
    drifts: list[str] = []

    for skill_name in en_skills:
        en_skill_dir = en_root / skill_name
        en_md_path = en_skill_dir / "SKILL.md"
        en_text = en_md_path.read_text(encoding="utf-8")
        m = FM_RE.match(en_text)
        if not m:
            drifts.append(f"en/{skill_name}/SKILL.md: missing YAML frontmatter")
            continue

        en_fm = m.group(1)
        compatibility = extract_field(en_fm, "compatibility")
        author = extract_meta_field(en_fm, "author")
        category = extract_meta_field(en_fm, "category")
        sdlc_phase = extract_meta_field(en_fm, "sdlc_phase")

        # 1. Sync frontmatter metadata across all 4 languages (including en for version/license)
        for lang in LANGS:
            md_path = SKILLS_ROOT / lang / skill_name / "SKILL.md"
            if not md_path.exists():
                drifts.append(f"{lang}/{skill_name}/SKILL.md: missing file")
                continue
            original = md_path.read_text(encoding="utf-8")
            updated = sync_frontmatter(
                original,
                version=version,
                license_id=license_id,
                compatibility=compatibility,
                author=author,
                category=category,
                sdlc_phase=sdlc_phase,
            )
            if updated != original:
                fm_changed += 1
                drifts.append(f"{lang}/{skill_name}/SKILL.md: frontmatter out of sync with skill.json / en")
                if not check_only:
                    md_path.write_text(updated, encoding="utf-8")

        # 2. Sync shared root scripts -> skills/en, then skills/en -> vi, zh, ja
        en_scripts_dir = en_skill_dir / "scripts"
        if en_scripts_dir.is_dir():
            for en_script in sorted(en_scripts_dir.glob("*.py")):
                root_shared = ROOT / "scripts" / en_script.name
                if root_shared.is_file():
                    root_bytes = root_shared.read_bytes()
                    if en_script.read_bytes() != root_bytes:
                        scripts_changed += 1
                        drifts.append(f"en/{skill_name}/scripts/{en_script.name}: differs from scripts/{en_script.name}")
                        if not check_only:
                            shutil.copy2(root_shared, en_script)
                src_bytes = root_shared.read_bytes() if root_shared.is_file() else en_script.read_bytes()
                for lang in TARGET_LANGS:
                    dst_script = SKILLS_ROOT / lang / skill_name / "scripts" / en_script.name
                    if not dst_script.exists() or dst_script.read_bytes() != src_bytes:
                        scripts_changed += 1
                        drifts.append(f"{lang}/{skill_name}/scripts/{en_script.name}: differs from canonical source")
                        if not check_only:
                            dst_script.parent.mkdir(parents=True, exist_ok=True)
                            shutil.copy2(root_shared if root_shared.is_file() else en_script, dst_script)

    return fm_changed, scripts_changed, drifts


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Sync 4-language ITBA skills from single canonical source.")
    parser.add_argument("--check", action="store_true", help="Check for drift without modifying files")
    args = parser.parse_args(argv)

    fm_changed, scripts_changed, drifts = run_sync(check_only=args.check)
    if args.check:
        if drifts:
            for d in drifts[:20]:
                print(f"[DRIFT] {d}")
            if len(drifts) > 20:
                print(f"... and {len(drifts) - 20} more drift(s)")
            print(
                f"[FAIL] Single-source sync check failed: {fm_changed} SKILL.md and {scripts_changed} script drift(s). "
                "Run `python3 scripts/sync_skills.py` to fix."
            )
            return 1
        print("[PASS] All 124 packages (en/vi/zh/ja) are in sync with skill.json and canonical en sources.")
        return 0

    print(
        f"[SYNC] Updated {fm_changed} SKILL.md frontmatter(s) and {scripts_changed} validator script(s) across 124 packages."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
