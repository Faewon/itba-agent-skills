#!/usr/bin/env python3
"""
Deterministic Validator for BABOK v3 BA Planning, Governance & Information Management Plans.

Checks:
1. Explicit BA Approach declaration (Predictive, Adaptive, or Hybrid).
2. Governance coverage (Decision Making, Change Control, Prioritization, Approvals).
3. Information Management & Requirements Architecture coverage (Traceability, Attributes, Reuse, Viewpoints).
4. BA Performance Metrics / KPIs & Lessons Learned coverage.
5. Zero unresolved [TO BE CONFIRMED] markers unless --allow-tbc is passed.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

APPROACH_RE = re.compile(r"\b(?:predictive|adaptive|hybrid)\b", re.IGNORECASE)
GOV_RE = re.compile(r"(?:change\s+control|ccb|decision\s+making|approval|sign-?off)", re.IGNORECASE)
TRACE_RE = re.compile(r"(?:traceability|rtm|derive|satisfy|validate)", re.IGNORECASE)
ATTR_RE = re.compile(r"(?:attribute|reuse|reusing|repository|viewpoint|architecture)", re.IGNORECASE)
KPI_RE = re.compile(r"(?:performance|kpi|metric|lessons\s+learned|retrospective)", re.IGNORECASE)
TBC_RE = re.compile(r"\[(?:TO BE CONFIRMED|CẦN XÁC NHẬN|待确认|要確認)\]", re.IGNORECASE)


def validate_ba_plan(path: Path, allow_tbc: bool = False) -> list[str]:
    if not path.is_file():
        return [f"File not found: {path}"]
    text = path.read_text(encoding="utf-8")
    errors: list[str] = []
    if not APPROACH_RE.search(text):
        errors.append("Missing explicit BA Approach declaration (Predictive, Adaptive, or Hybrid).")
    if not GOV_RE.search(text):
        errors.append("Missing BA Governance section (Decision Making, Change Control, Approvals).")
    if not TRACE_RE.search(text):
        errors.append("Missing Traceability Approach (RTM / Derive-Depends-Satisfy-Validate).")
    if not ATTR_RE.search(text):
        errors.append("Missing Information Management details (Requirements Attributes, Reuse, or Viewpoints).")
    if not KPI_RE.search(text):
        errors.append("Missing BA Performance Metrics / KPIs and Lessons Learned section.")
    tbc = TBC_RE.findall(text)
    if tbc and not allow_tbc:
        errors.append(f"Found {len(tbc)} unresolved [TO BE CONFIRMED] marker(s); resolve or pass --allow-tbc.")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate a BABOK v3 BA Planning & Governance document.")
    parser.add_argument("path", help="Path to BA Planning & Governance Markdown file")
    parser.add_argument("--allow-tbc", action="store_true", help="Allow unresolved [TO BE CONFIRMED] markers")
    args = parser.parse_args()
    errs = validate_ba_plan(Path(args.path), allow_tbc=args.allow_tbc)
    if errs:
        for e in errs:
            print(f"[FAIL] {e}")
        return 1
    print(f"[PASS] {args.path} — BA Planning & Governance validation passed with 0 errors.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
