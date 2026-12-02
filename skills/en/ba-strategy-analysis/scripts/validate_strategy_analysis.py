#!/usr/bin/env python3
"""
Deterministic Validator for BABOK v3 Strategy Analysis & Change Strategy Artifacts (EN/VI/ZH/JA).
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

BACCM_CHECKS = (
    ("Change", re.compile(r"(?:\bchange\b|thay\s+đổi|变更|変革)", re.IGNORECASE)),
    ("Need", re.compile(r"(?:\bneed\b|nhu\s+cầu|需求|ニーズ)", re.IGNORECASE)),
    ("Solution", re.compile(r"(?:\bsolution\b|giải\s+pháp|解决方案|ソリューション)", re.IGNORECASE)),
    ("Stakeholder", re.compile(r"(?:\bstakeholder\b|bên\s+liên\s+quan|干系人|ステークホルダー)", re.IGNORECASE)),
    ("Value", re.compile(r"(?:\bvalue\b|giá\s+trị|价值|価値)", re.IGNORECASE)),
    ("Context", re.compile(r"(?:\bcontext\b|bối\s+cảnh|上下文|コンテキスト)", re.IGNORECASE)),
)
SWOT_CHECKS = (
    ("Strengths", re.compile(r"(?:\bstrengths?\b|điểm\s+mạnh|优势|強み)", re.IGNORECASE)),
    ("Weaknesses", re.compile(r"(?:\bweakness(?:es)?\b|điểm\s+yếu|劣势|弱み)", re.IGNORECASE)),
    ("Opportunities", re.compile(r"(?:\bopportunit(?:y|ies)\b|cơ\s+hội|机会|機会)", re.IGNORECASE)),
    ("Threats", re.compile(r"(?:\bthreats?\b|thách\s+thức|威胁|脅威)", re.IGNORECASE)),
)
CURRENT_RE = re.compile(r"(?:current\s+state|hiện\s+trạng|现状|現行)", re.IGNORECASE)
FUTURE_RE = re.compile(r"(?:future\s+state|tương\s+lai|目标状态|将来像)", re.IGNORECASE)
RCA_RE = re.compile(
    r"(?:root\s+cause|5\s+whys|five\s+whys|fishbone|ishikawa|nguyên\s+nhân\s+gốc|5\s+tại\s+sao|xương\s+cá|根因|5个为什么|鱼骨|根本原因|なぜなぜ|特性要因)",
    re.IGNORECASE,
)
READINESS_RE = re.compile(r"(?:enterprise\s+readiness|sẵn\s+sàng\s+doanh\s+nghiệp|企业就绪|組織準備)", re.IGNORECASE)
TRN_RE = re.compile(r"\bTRN-\d+\b")
TBC_RE = re.compile(r"\[(?:TO BE CONFIRMED|CẦN XÁC NHẬN|待确认|要確認)\]", re.IGNORECASE)


def validate_strategy(path: Path, allow_tbc: bool = False) -> list[str]:
    if not path.is_file():
        return [f"File not found: {path}"]
    text = path.read_text(encoding="utf-8")
    errors: list[str] = []

    missing_baccm = [name for name, pat in BACCM_CHECKS if not pat.search(text)]
    if missing_baccm:
        errors.append(f"Missing BACCM core concept(s): {', '.join(missing_baccm)}.")
    if not CURRENT_RE.search(text) or not FUTURE_RE.search(text):
        errors.append("Missing explicit 'Current State' and/or 'Future State' analysis sections.")
    missing_swot = [name for name, pat in SWOT_CHECKS if not pat.search(text)]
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
    parser.add_argument("--allow-tbc", action="store_true", help="Allow unresolved TBC markers")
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
