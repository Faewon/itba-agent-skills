#!/usr/bin/env python3
"""
Deterministic Validator for BABOK v3 Solution Evaluation Reports (Chapter 8).

Checks:
1. All 4 Balanced Scorecard dimensions (Financial, Customer, Business Process, Learning & Growth).
2. Quantitative Target vs. Actual KPI variance table (KPI-xx).
3. Explicit separation of BOTH Solution Limitations (SLIM-xx) and Enterprise Limitations (ELIM-xx).
4. Actionable Value-Increase Recommendations (REC-xx) with Sunk Cost / Retire or Optimize awareness.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

BSC_DIMS = (
    ("Financial", re.compile(r"\bfinancial\b", re.IGNORECASE)),
    ("Customer", re.compile(r"\bcustomer\b", re.IGNORECASE)),
    ("Business Process", re.compile(r"business\s+process", re.IGNORECASE)),
    ("Learning & Growth", re.compile(r"learning\s*(?:&|and)\s*growth", re.IGNORECASE)),
)
KPI_RE = re.compile(r"\bKPI-\d+\b")
VARIANCE_RE = re.compile(r"(?:target.*actual|actual.*target|variance)", re.IGNORECASE | re.DOTALL)
SLIM_RE = re.compile(r"\bSLIM-\d+\b")
ELIM_RE = re.compile(r"\bELIM-\d+\b")
REC_RE = re.compile(r"(?:\bREC-\d+\b|recommended\s+actions|recommendations)", re.IGNORECASE)
SUNK_OR_DISP_RE = re.compile(r"(?:sunk\s+cost|retire\s+solution|organizational\s+change|eliminate\s+redundancy|avoid\s+waste)", re.IGNORECASE)


def validate_solution_eval(path: Path) -> list[str]:
    if not path.is_file():
        return [f"File not found: {path}"]
    text = path.read_text(encoding="utf-8")
    errors: list[str] = []

    missing_dims = [name for name, pat in BSC_DIMS if not pat.search(text)]
    if missing_dims:
        errors.append(f"Incomplete Balanced Scorecard coverage; missing dimension(s): {', '.join(missing_dims)}.")
    if not KPI_RE.search(text) or not VARIANCE_RE.search(text):
        errors.append("Missing quantitative Target vs. Actual KPI performance variance analysis ('KPI-xx').")
    if not SLIM_RE.search(text):
        errors.append("Missing internal Solution Limitations section ('SLIM-xx' — BABOK 8.3).")
    if not ELIM_RE.search(text):
        errors.append("Missing external Enterprise Limitations section ('ELIM-xx' — BABOK 8.4).")
    if not REC_RE.search(text) or not SUNK_OR_DISP_RE.search(text):
        errors.append("Missing BABOK 8.5 Recommended Actions with Sunk Cost / Disposition awareness (e.g., Organizational Change, Retire Solution).")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate a BABOK v3 Solution Evaluation Markdown report.")
    parser.add_argument("path", help="Path to Solution Evaluation Markdown file")
    args = parser.parse_args()
    errs = validate_solution_eval(Path(args.path))
    if errs:
        for e in errs:
            print(f"[FAIL] {e}")
        return 1
    print(f"[PASS] {args.path} — Solution Evaluation validation passed with 0 errors.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
