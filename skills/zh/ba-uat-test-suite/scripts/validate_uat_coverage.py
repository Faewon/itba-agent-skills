#!/usr/bin/env python3
"""
Deterministic Validator for BA UAT Test Suites & End-to-End RTM Coverage.

Checks UAT Markdown specification files (+ optional upstream BRD/SRS files) for:
1. Presence of UAT Entry & Exit Criteria ('Entry Criteria'/'Tiêu chí bắt đầu', 'Exit Criteria'/'Tiêu chí kết thúc').
2. Presence of TC-xx test cases covering BOTH Positive/Happy and Negative/Boundary/Edge categories.
3. 100% FR-xx test coverage: every FR-xx defined/referenced is mapped on at least one line containing a TC-xx.
4. Presence of UAT Sign-Off / Approval section ('Sign-Off', 'Phê duyệt', 'Ký duyệt', 'Nghiệm thu').
5. Zero unresolved [TO BE CONFIRMED] / [CẦN XÁC NHẬN] markers unless --allow-tbc is passed.

Usage:
  python3 scripts/validate_uat_coverage.py uat-cases.md [brd.md] [--allow-tbc]
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

TC_RE = re.compile(r"\bTC-\d+\b")
FR_RE = re.compile(r"\bFR-\d+\b")
TBC_RE = re.compile(r"\[(?:TO BE CONFIRMED|CẦN XÁC NHẬN|待确认|要確認)\]", re.IGNORECASE)

ENTRY_RE = re.compile(
    r"(?:entry\s+criteria|tiêu\s+chí\s+bắt\s+đầu|điều\s+kiện\s+bắt\s+đầu|tiêu\s+chí\s+đầu\s+vào|准入标准|入口条件|開始条件|エントリー基準)",
    re.IGNORECASE,
)
EXIT_RE = re.compile(
    r"(?:exit\s+criteria|tiêu\s+chí\s+kết\s+thúc|điều\s+kiện\s+kết\s+thúc|tiêu\s+chí\s+đầu\s+ra|准出标准|出口条件|終了条件|イグジット基準)",
    re.IGNORECASE,
)
SIGNOFF_RE = re.compile(
    r"(?:sign-?off|phê\s+duyệt\s+uat|ký\s+duyệt|biên\s+bản\s+nghiệm\s+thu|验收签字|签署确认|签字确认|受入承認|サインオフ|検収承認)",
    re.IGNORECASE,
)
HAPPY_CAT_RE = re.compile(
    r"(?:happy\s*path|positive|luồng\s+chính|tích\s+cực|thành\s+công|正向|正常流程|正常系)",
    re.IGNORECASE,
)
NEG_BOUNDARY_CAT_RE = re.compile(
    r"(?:negative|boundary|\bBVA\b|tiêu\s+cực|ngoại\s+lệ|giá\s+trị\s+biên|biên|负向|异常|边界值|異常系|境界値)",
    re.IGNORECASE,
)


def validate_uat_files(paths: list[Path], allow_tbc: bool = False) -> tuple[dict, list[str]]:
    errors: list[str] = []
    if not paths:
        return {}, ["No UAT Markdown files provided."]

    primary_uat = paths[0]
    if not primary_uat.is_file():
        return {}, [f"File not found: {primary_uat}"]

    uat_text = primary_uat.read_text(encoding="utf-8")
    all_fr: set[str] = set(FR_RE.findall(uat_text))
    covered_fr: set[str] = set()
    found_tc: set[str] = set(TC_RE.findall(uat_text))
    tbc_hits: list[str] = []

    for p in paths[1:]:
        if p.is_file():
            all_fr.update(FR_RE.findall(p.read_text(encoding="utf-8")))

    for idx, line in enumerate(uat_text.splitlines(), start=1):
        if TBC_RE.search(line):
            tbc_hits.append(f"{primary_uat.name}:{idx}")
        if TC_RE.search(line):
            covered_fr.update(FR_RE.findall(line))

    if not ENTRY_RE.search(uat_text) or not EXIT_RE.search(uat_text):
        errors.append("Missing explicit UAT Entry Criteria and/or Exit Criteria section.")

    if not found_tc:
        errors.append("No UAT Test Case identifiers ('TC-xx') found.")

    if not HAPPY_CAT_RE.search(uat_text):
        errors.append("Missing Positive / Happy Path test category in UAT suite.")
    if not NEG_BOUNDARY_CAT_RE.search(uat_text):
        errors.append("Missing Negative and/or Boundary Value Analysis (BVA) test category in UAT suite.")

    untested_fr = sorted(all_fr - covered_fr)
    if untested_fr:
        errors.append(f"FR-xx not mapped to any TC-xx row: {', '.join(untested_fr)}")

    if not SIGNOFF_RE.search(uat_text):
        errors.append("Missing UAT Sign-Off / Approval section.")

    if tbc_hits and not allow_tbc:
        errors.append(
            f"Unresolved [TO BE CONFIRMED]/[CẦN XÁC NHẬN] markers ({len(tbc_hits)}): {', '.join(tbc_hits[:6])}"
        )

    summary = {
        "tc_count": len(found_tc),
        "fr_total": len(all_fr),
        "fr_covered": len(covered_fr),
        "tbc_count": len(tbc_hits),
    }
    return summary, errors


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Validate UAT Test Suite completeness, 6-category diversity, and FR -> TC coverage."
    )
    parser.add_argument("paths", nargs="+", help="Primary UAT Markdown file (+ optional BRD/SRS files)")
    parser.add_argument(
        "--allow-tbc",
        action="store_true",
        help="Allow unresolved [TO BE CONFIRMED] / [CẦN XÁC NHẬN] markers in draft templates",
    )
    args = parser.parse_args()

    summary, errors = validate_uat_files([Path(p) for p in args.paths], allow_tbc=args.allow_tbc)
    if summary:
        print(
            f"Validated UAT Suite | TC={summary['tc_count']} | "
            f"FR Covered={summary['fr_covered']}/{summary['fr_total']} | TBC={summary['tbc_count']}"
        )
    if errors:
        for err in errors:
            print(f"[FAIL] {err}")
        return 1

    print("[PASS] UAT Test Suite & RTM validation passed with 0 errors.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
