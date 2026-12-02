#!/usr/bin/env python3
"""
Deterministic Agile User Story & BDD Acceptance Criteria Validator.

Checks:
1. Presence of at least one US-xx identifier (e.g., US-01).
2. Canonical Agile story statement per story (EN or VI):
   - EN: "As a <role> ... I want <goal> ... so that <benefit>"
   - VI: "Là <vai trò> ... tôi muốn <mục tiêu> ... để <lợi ích>"
3. At least 2 complete Given/When/Then (or Giả sử/Khi/Thì) Acceptance Criteria
   blocks per User Story.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

US_ID_RE = re.compile(r"\bUS-\d+\b")
HEADING_RE = re.compile(r"^(#{1,4})\s+(.*)$")

EN_STORY_RE = re.compile(
    r"\bas\s+an?\b.+?\bi\s+want\b.+?\bso\s+that\b", re.IGNORECASE | re.DOTALL
)
VI_STORY_RE = re.compile(
    r"\blà\b.+?\btôi\s+muốn\b.+?\bđể\b", re.IGNORECASE | re.DOTALL
)
ZH_STORY_RE = re.compile(
    r"作为.+?(?:我希望|我想要|我要).+?(?:以便|从而|以实现)", re.DOTALL
)
JA_STORY_RE = re.compile(
    r"(?:として.+?(?:したい|できるようにしたい|を望む).+?(?:ため|ために|ことで)|(?:ため|ために).+?として.+?(?:したい|できるようにしたい|を望む))", re.DOTALL
)

INLINE_EN_GWT_RE = re.compile(r"\bgiven\b.+?\bwhen\b.+?\bthen\b", re.IGNORECASE)
INLINE_VI_GWT_RE = re.compile(r"\bgiả\s+sử\b.+?\bkhi\b.+?\bthì\b", re.IGNORECASE)
INLINE_ZH_GWT_RE = re.compile(r"(?:假设|假如|给定).+?当.+?(?:那么|则)")
INLINE_JA_GWT_RE = re.compile(r"(?:前提|もし).+?(?:とき|操作|場合).+?(?:結果|ならば|こと)")

GIVEN_LINE_RE = re.compile(
    r"^\s*(?:>\s*)*(?:[-*+]|\d+[.)])?\s*(?:\*\*|__|\*|_)?(?:given|giả\s+sử|假设|假如|给定|前提|前提条件)(?:\*\*|__|\*|_)?(?:\s|[:：])",
    re.IGNORECASE,
)
WHEN_LINE_RE = re.compile(
    r"^\s*(?:>\s*)*(?:[-*+]|\d+[.)])?\s*(?:\*\*|__|\*|_)?(?:when|khi|当|操作|実行|もし)(?:\*\*|__|\*|_)?(?:\s|[:：])",
    re.IGNORECASE,
)
THEN_LINE_RE = re.compile(
    r"^\s*(?:>\s*)*(?:[-*+]|\d+[.)])?\s*(?:\*\*|__|\*|_)?(?:then|thì|那么|则|結果|期待結果|ならば)(?:\*\*|__|\*|_)?(?:\s|[:：])",
    re.IGNORECASE,
)


def extract_story_sections(md_text: str) -> list[tuple[str, str]]:
    """Split Markdown into (us_id, section_text) blocks, or fallback to whole document."""
    lines = md_text.splitlines()
    us_headings: list[tuple[int, int, str]] = []
    for idx, line in enumerate(lines):
        m_h = HEADING_RE.match(line)
        if not m_h:
            continue
        level = len(m_h.group(1))
        title = m_h.group(2)
        m_us = US_ID_RE.search(title)
        if m_us:
            us_headings.append((idx, level, m_us.group(0)))

    if not us_headings:
        found = sorted(set(US_ID_RE.findall(md_text)))
        if not found:
            return []
        return [(", ".join(found), md_text)]

    min_level = min(level for _, level, _ in us_headings)
    primary_headings = [(idx, level, us_id) for idx, level, us_id in us_headings if level == min_level]

    sections: list[tuple[str, str]] = []
    for start_idx, level, us_id in primary_headings:
        end_idx = len(lines)
        for scan_idx in range(start_idx + 1, len(lines)):
            m_next = HEADING_RE.match(lines[scan_idx])
            if m_next and len(m_next.group(1)) <= level:
                end_idx = scan_idx
                break
        sections.append((us_id, "\n".join(lines[start_idx:end_idx])))
    return sections


def count_gwt_blocks(section_text: str) -> int:
    g_count = 0
    w_count = 0
    t_count = 0
    for raw in section_text.splitlines():
        if INLINE_EN_GWT_RE.search(raw) or INLINE_VI_GWT_RE.search(raw) or INLINE_ZH_GWT_RE.search(raw) or INLINE_JA_GWT_RE.search(raw):
            g_count += 1
            w_count += 1
            t_count += 1
            continue
        if GIVEN_LINE_RE.match(raw):
            g_count += 1
        elif WHEN_LINE_RE.match(raw):
            w_count += 1
        elif THEN_LINE_RE.match(raw):
            t_count += 1
    return min(g_count, w_count, t_count)


def audit_user_stories_text(md_text: str, min_ac: int = 2) -> list[str]:
    errors: list[str] = []
    sections = extract_story_sections(md_text)
    if not sections:
        errors.append("No User Story ID matching 'US-\\d+' (e.g., US-01) found in Markdown file.")
        return errors

    for us_id, section_text in sections:
        normalized = re.sub(r"[*_`>]", " ", section_text)
        normalized = re.sub(r"\s+", " ", normalized)

        has_story_stmt = bool(EN_STORY_RE.search(normalized) or VI_STORY_RE.search(normalized) or ZH_STORY_RE.search(normalized) or JA_STORY_RE.search(normalized))
        if not has_story_stmt:
            errors.append(
                f"[{us_id}] Missing canonical User Story statement "
                "('As a ... I want ... so that ...' or 'Là ... tôi muốn ... để ...')."
            )

        ac_blocks = count_gwt_blocks(section_text)
        if ac_blocks < min_ac:
            errors.append(
                f"[{us_id}] Found {ac_blocks} complete Given/When/Then (or Giả sử/Khi/Thì) "
                f"Acceptance Criteria block(s); minimum {min_ac} required."
            )

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(
        description=(
            "Validate Markdown Agile User Story backlogs for US-xx IDs, "
            "As a/I want/so that (or Là/tôi muốn/để) format, and >=2 Given/When/Then AC blocks."
        )
    )
    parser.add_argument(
        "files",
        nargs="+",
        help="One or more Markdown User Story backlog (.md) files",
    )
    parser.add_argument(
        "--min-ac",
        type=int,
        default=2,
        help="Minimum Given/When/Then (or Giả sử/Khi/Thì) AC blocks per story (default: 2)",
    )
    args = parser.parse_args()

    total_errors = 0
    for raw in args.files:
        path = Path(raw)
        if not path.exists() or not path.is_file():
            print(f"[FAIL] File not found: {path}")
            total_errors += 1
            continue

        errs = audit_user_stories_text(path.read_text(encoding="utf-8"), min_ac=args.min_ac)
        if errs:
            total_errors += len(errs)
            print(f"[FAIL] {path}")
            for e in errs:
                print(f"   - {e}")
        else:
            print(f"[PASS] {path}")

    return 1 if total_errors else 0


if __name__ == "__main__":
    sys.exit(main())
