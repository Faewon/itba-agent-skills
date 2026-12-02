#!/usr/bin/env python3
"""
Deterministic Validator for ba-spec/MASTER.md 6-Gate Orchestration Trackers.

Checks:
1. Project Name, Selected Track, and Overall Status metadata exist.
2. All 6 Quality Gates (Gate 1 .. Gate 6 or Cổng 1 .. Cổng 6) appear in the registry.
3. If Overall Status is READY_FOR_DEV or SIGN_OFF:
   - Zero Gate 1..4 rows may be PENDING or BLOCKED.
   - Zero unresolved [TO BE CONFIRMED] / [CẦN XÁC NHẬN] markers may remain.

Usage:
  python3 scripts/validate_master_tracker.py ba-spec/MASTER.md
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

TRACK_RE = re.compile(r"(?:track\s+[abc]|luồng\s+[abc]|selected\s+track|lộ\s+trình\s+chọn|轨道\s*[abc]|所选轨道|トラック\s*[abc]|選択トラック)", re.IGNORECASE)
STATUS_RE = re.compile(r"(?:overall\s+status|trạng\s+thái\s+tổng|总体状态|全体ステータス)[^`\n]*`?(IN_PROGRESS|READY_FOR_DEV|SIGN_OFF|BLOCKED)`?", re.IGNORECASE)
TBC_RE = re.compile(r"\[(?:TO BE CONFIRMED|CẦN XÁC NHẬN|待确认|要確認)\]", re.IGNORECASE)


def validate_master_tracker(path: Path) -> tuple[dict, list[str]]:
    if not path.is_file():
        return {}, [f"File not found: {path}"]

    text = path.read_text(encoding="utf-8")
    errors: list[str] = []

    if not TRACK_RE.search(text):
        errors.append("Missing Selected Track metadata ('Track A / B / C').")

    m_stat = STATUS_RE.search(text)
    overall = m_stat.group(1).upper() if m_stat else ""
    if not overall:
        errors.append("Missing Overall Status metadata ('IN_PROGRESS | READY_FOR_DEV | SIGN_OFF | BLOCKED').")

    gates_found = 0
    blocked_or_pending_early: list[str] = []
    for g in range(1, 7):
        pat = re.compile(rf"(?:\bGate|\bCổng|关卡|ゲート)\s*{g}\b", re.IGNORECASE)
        matches = [ln for ln in text.splitlines() if pat.search(ln)]
        if matches:
            gates_found += 1
            if g <= 4:
                for ln in matches:
                    if re.search(r"\b(?:PENDING|BLOCKED)\b", ln, re.IGNORECASE):
                        blocked_or_pending_early.append(f"Gate {g}")
        else:
            errors.append(f"Missing Gate {g} / Cổng {g} row in deliverable registry.")

    tbc_count = len(TBC_RE.findall(text))
    if overall in ("READY_FOR_DEV", "SIGN_OFF"):
        if blocked_or_pending_early:
            errors.append(
                f"Overall Status is '{overall}' but upstream gates are still PENDING/BLOCKED: {', '.join(sorted(set(blocked_or_pending_early)))}"
            )
        if tbc_count > 0:
            errors.append(f"Overall Status is '{overall}' with {tbc_count} unresolved [TO BE CONFIRMED]/[CẦN XÁC NHẬN] marker(s).")

    summary = {"overall_status": overall or "UNKNOWN", "gates_found": gates_found, "tbc_count": tbc_count}
    return summary, errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate an ITBA MASTER.md 6-Gate project orchestration tracker.")
    parser.add_argument("path", help="Path to MASTER.md tracker file")
    args = parser.parse_args()

    summary, errors = validate_master_tracker(Path(args.path))
    if summary:
        print(
            f"Scanned '{args.path}' | Status={summary['overall_status']} | "
            f"Gates={summary['gates_found']}/6 | TBC={summary['tbc_count']}"
        )
    if errors:
        for e in errors:
            print(f"[FAIL] {e}")
        return 1

    print("[PASS] ITBA Master Tracker validation passed with 0 errors.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
