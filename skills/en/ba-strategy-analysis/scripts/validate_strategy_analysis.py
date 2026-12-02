#!/usr/bin/env python3
"""
Deterministic Validator for BABOK v3 Strategy Analysis & Change Strategy Artifacts.

Checks:
1. All 6 BACCM core concepts (Change, Need, Solution, Stakeholder, Value, Context).
2. Current State and Future State sections.
3. All 4 SWOT quadrants (Strengths, Weaknesses, Opportunities, Threats).
4. Root Cause Analysis (5 Whys or Fishbone / Ishikawa).
5. Enterprise Readiness Assessment.
6. At least one temporary Transition Requirement (TRN-xx).
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

BACCM = ("Change", "Need", "Solution", "Stakeholder", "Value", "Context")
SWOT = ("Strengths", "Weaknesses", "Opportunities", "Threats")
CURRENT_RE = re.compile(r"current\s+state", re.IGNORECASE)
FUTURE_RE = re.compile(r"future\s+state", re.IGNORECASE)
RCA_RE = re.compile(r"(?:root\s+cause|5\s+whys|five\s+whys|fishbone|ishikawa)", re.IGNORECASE)
READINESS_RE = re.compile(r"enterprise\s+readiness", re.IGNORECASE)
TRN_RE = re.compile(r"\bTRN-\d+\b")
TBC_RE = re.compile(r"\[(?:TO BE CONFIRMED|CẦN XÁC NHẬN|待确认|要確認)\]", re.IGNORECASE)


def validate_strategy(path: Path, allow_tbc: bool = False) -> list[str]:
    if not path.is_file():
        return [f"File not found: {path}"]
    text = path.read_text(encoding="utf-8")
    errors: list[str] = []

    missing_baccm = [c for c in BACCM if not re.search(rf"\b{c}\b", text, re.IGNORECASE)]
    if missing_baccm:
        errors.append(f"Missing BACCM core concept(s): {', '.join(missing_baccm)}.")
    if not CURRENT_RE.search(text) or not FUTURE_RE.search(text):
        errors.append("Missing explicit 'Current State' and/or 'Future State' analysis sections.")
    missing_swot = [q for q in SWOT if not re.search(rf"\b{q}\b", text, re.IGNORECASE)]
    if missing_swot:
        errors.append(f"Incomplete SWOT Analysis; missing quadrant(s): {', '.join(missing_swot)}.")
    if not RCA_RE.search(text):
        errors.append("Missing Root Cause Analysis (5 Whys or Fishbone/Ishikawa).")
    if not READINESS_RE.search(text):
        errors.append("Missing Enterprise Readiness Assessment section.")
    if not TRN_RE.search(text):
        errors.append("Missing Transition Requirements ('TRN-xx') for Current-to-Future state cutover.")
    tbc = TBC_RE.findall(text)
    if tbc and not allow_tbc:
        errors.append(f"Found {len(tbc)} unresolved [TO BE CONFIRMED] marker(s); resolve or pass --allow-tbc.")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate a BABOK v3 Strategy Analysis Markdown file.")
    parser.add_argument("path", help="Path to Strategy Analysis Markdown file")
    parser.add_argument("--allow-tbc", action="store_true", help="Allow unresolved [TO BE CONFIRMED] markers")
    args = parser.parse_args()
    errs = validate_strategy(Path(args.path), allow_tbc=args.allow_tbc)
    if errs:
        for e in errs:
            print(f"[FAIL] {e}")
        return 1
    print(f"[PASS] {args.path} — Strategy Analysis validation passed with 0 errors.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
