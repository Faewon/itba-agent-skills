#!/usr/bin/env python3
"""Deterministic multilingual validator for Release Readiness, SOP & Hypercare Plans."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

TBC_RE = re.compile(r"\[(?:TO BE CONFIRMED|CẦN XÁC NHẬN|待确认|要確認)\]", re.IGNORECASE)


def validate_release_readiness(path: Path, allow_tbc: bool = False) -> list[str]:
    text = path.read_text(encoding="utf-8")
    errors: list[str] = []

    if not re.search(r"\bORR-\d+\b", text):
        errors.append("Missing Operational Readiness Review checklist IDs (ORR-xx).")

    if not re.search(r"(canary|feature.?flag|kill.?switch|phased rollout|triển khai từng phần|cờ tính năng|灰度|特性开关|カナリア|フィーチャーフラグ|段階展開)", text, re.IGNORECASE):
        errors.append("Missing Phased Rollout / Canary / Feature Flag & Kill-Switch section.")

    if not re.search(r"(sop|training|enablement|đào tạo|hướng dẫn vận hành|培训|操作手册|研修|運用手順書)", text, re.IGNORECASE):
        errors.append("Missing Role-Based SOP & End-User Training section.")

    if not re.search(r"(hypercare|l1|l2|l3|war.?room|escalation|trực chiến|leo thang|护航|升级|ハイパーケア|エスカレーション)", text, re.IGNORECASE):
        errors.append("Missing Hypercare War-Room & L1/L2/L3 Support Escalation SLA matrix.")

    if not re.search(r"(go/no-go|sign.?off|approval|phê duyệt|ký duyệt|上线评审|签字|承認|サインオフ)", text, re.IGNORECASE):
        errors.append("Missing Go/No-Go Decision & Sign-Off section.")

    if not allow_tbc and TBC_RE.search(text):
        errors.append("Unresolved TBC confirmation markers remain (pass --allow-tbc for drafts).")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate a Release Readiness, SOP & Hypercare Plan.")
    parser.add_argument("file", help="Path to release readiness Markdown file")
    parser.add_argument("--allow-tbc", action="store_true", help="Allow TBC markers in draft mode")
    args = parser.parse_args()

    p = Path(args.file)
    if not p.exists():
        print(f"[FAIL] File not found: {p}")
        return 1

    errs = validate_release_readiness(p, allow_tbc=args.allow_tbc)
    if errs:
        print(f"[FAIL] {p} failed Release Readiness validation:")
        for e in errs:
            print(f"  - {e}")
        return 1

    print(f"[PASS] {p} — Release Readiness validation passed with 0 errors.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
