#!/usr/bin/env python3
"""
Deterministic ISO/IEC/IEEE 29148 SRS / Enterprise FSD Validator.

Checks Markdown SRS documents (EN & VI) for:
1. At least one `SYS-xx` system requirement, with every `SYS-xx` entry tracing to >= 1 `FR-xx`.
2. System Context / External Interfaces section presence.
3. Quantified NFR section including explicit `RTO`, `RPO`, and numeric SLA/latency metrics.
4. Every declared `CRON-xx` batch job specifies both a schedule expression/window AND
   retry / error / alert / idempotency handling.
5. Unresolved `[TO BE CONFIRMED]` / `[CẦN XÁC NHẬN]` placeholders (blocked unless `--allow-tbc` is passed).

Usage:
  python3 scripts/validate_srs_doc.py templates/srs-template.md
  python3 scripts/validate_srs_doc.py --allow-tbc draft-srs.md
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

SYS_ID_RE = re.compile(r"\bSYS-\d+\b")
FR_ID_RE = re.compile(r"\bFR-\d+\b")
CRON_ID_RE = re.compile(r"\bCRON-\d+\b")
TBC_RE = re.compile(r"\[(?:TO BE CONFIRMED|CẦN XÁC NHẬN|待确认|要確認)\]", re.IGNORECASE)

CONTEXT_SECTION_RE = re.compile(
    r"^#{1,3}\s+.*(?:"
    r"System Context|External Interface|System Boundary|"
    r"Bối cảnh Hệ thống|Giao diện Ngoại vi|Tích hợp Ngoại vi|Ranh giới Hệ thống|"
    r"系统上下文|外部接口|系统边界|システムコンテキスト|外部インターフェース|システム境界"
    r")",
    re.IGNORECASE | re.MULTILINE,
)

NFR_METRIC_RE = re.compile(
    r"(?:\b\d+(?:[.,]\d+)?\s*(?:ms|s|sec|seconds?|giây|min|minutes?|phút|h|hours?|giờ|%|tps|rps|ccu)\b|\d+(?:[.,]\d+)?\s*(?:毫秒|秒|分钟|小时|ミリ秒|分|時間|%))",
    re.IGNORECASE,
)
RTO_RE = re.compile(r"\bRTO\b")
RPO_RE = re.compile(r"\bRPO\b")

SCHEDULE_RE = re.compile(
    r"(?:"
    r"(?:[\d\*\/,\-]+\s+){4,5}[\d\*\/,\-\?]+|"
    r"\b(?:UTC|GMT[+-]\d+|JST|CST|Asia/[A-Za-z_]+|daily|hourly|nightly|weekly|hàng ngày|mỗi\s+\d+\s*phút)\b|"
    r"每日|每天|每小时|每\s*\d+\s*分钟|毎日|毎時|\d+\s*分毎"
    r")",
    re.IGNORECASE,
)
CRON_RESILIENCE_RE = re.compile(
    r"(?:\b(?:"
    r"retry|retries|backoff|dead-letter|dlq|alert|pagerduty|slack|idempoten\w*|lock|"
    r"thử lại|cảnh báo|khóa|bất biến|hàng đợi lỗi"
    r")\b|重试|告警|死信|幂等|锁定|リトライ|アラート|冪等|デッドレター|ロック)",
    re.IGNORECASE,
)


def _extract_id_contexts(lines: list[str], pattern: re.Pattern[str]) -> dict[str, str]:
    """Collect surrounding row/paragraph context for each matched ID."""
    contexts: dict[str, list[str]] = {}
    for idx, line in enumerate(lines):
        ids_in_line = pattern.findall(line)
        if not ids_in_line:
            continue
        # Capture current line plus up to 6 subsequent lines (handles both table rows and bullet blocks)
        window = [line]
        if not line.lstrip().startswith("|"):
            for nxt in lines[idx + 1 : idx + 7]:
                if nxt.lstrip().startswith("#") or pattern.search(nxt):
                    break
                window.append(nxt)
        joined = " ".join(window)
        for item_id in ids_in_line:
            contexts.setdefault(item_id, []).append(joined)
    return {k: " ".join(v) for k, v in contexts.items()}


def validate_srs_text(text: str, allow_tbc: bool = False) -> tuple[dict, list[str]]:
    errors: list[str] = []
    lines = text.splitlines()

    # 1. TBC check
    tbc_matches = TBC_RE.findall(text)
    if tbc_matches and not allow_tbc:
        errors.append(
            f"Found {len(tbc_matches)} unresolved '[TO BE CONFIRMED]' / '[CẦN XÁC NHẬN]' marker(s). "
            "Resolve before baseline sign-off or pass --allow-tbc for discovery drafts."
        )

    # 2. System Context & External Interfaces check
    if not CONTEXT_SECTION_RE.search(text):
        errors.append(
            "Missing 'System Context & External Interfaces' ('Bối cảnh Hệ thống & Giao diện Ngoại vi') section heading."
        )

    # 3. SYS-xx -> FR-xx traceability
    sys_contexts = _extract_id_contexts(lines, SYS_ID_RE)
    if not sys_contexts:
        errors.append("No 'SYS-xx' system requirements found (expected at least SYS-01).")
    else:
        for sys_id, ctx in sorted(sys_contexts.items()):
            has_fr = bool(FR_ID_RE.search(ctx))
            has_tbc = bool(TBC_RE.search(ctx))
            if not has_fr and not (allow_tbc and has_tbc):
                errors.append(
                    f"Requirement '{sys_id}' does not trace to any upstream 'FR-xx' identifier in its specification row/block."
                )

    # 4. NFR / RTO / RPO & quantified metrics check
    has_rto = bool(RTO_RE.search(text))
    has_rpo = bool(RPO_RE.search(text))
    metric_hits = NFR_METRIC_RE.findall(text)

    if not has_rto and not (allow_tbc and tbc_matches):
        errors.append("Missing explicit 'RTO' (Recovery Time Objective) target in NFR section.")
    if not has_rpo and not (allow_tbc and tbc_matches):
        errors.append("Missing explicit 'RPO' (Recovery Point Objective) target in NFR section.")
    if len(metric_hits) < 2 and not (allow_tbc and tbc_matches):
        errors.append(
            "Insufficient quantified NFR metrics (expected >= 2 measurable targets with units like ms, s, min, %, TPS, CCU)."
        )

    # 5. CRON-xx validation (if any CRON-xx jobs are declared)
    cron_contexts = _extract_id_contexts(lines, CRON_ID_RE)
    for cron_id, ctx in sorted(cron_contexts.items()):
        has_tbc = bool(TBC_RE.search(ctx))
        if not SCHEDULE_RE.search(ctx) and not (allow_tbc and has_tbc):
            errors.append(
                f"Batch job '{cron_id}' is missing a cron schedule expression or explicit timezone/schedule window."
            )
        if not CRON_RESILIENCE_RE.search(ctx) and not (allow_tbc and has_tbc):
            errors.append(
                f"Batch job '{cron_id}' is missing retry, backoff, lock, idempotency, or failure alert handling."
            )

    summary = {
        "sys_count": len(sys_contexts),
        "cron_count": len(cron_contexts),
        "metric_count": len(metric_hits),
        "tbc_count": len(tbc_matches),
    }
    return summary, errors


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Validate ISO/IEC/IEEE 29148 SRS / Enterprise FSD Markdown documents."
    )
    parser.add_argument("files", nargs="+", help="Path(s) to SRS Markdown (.md) file(s)")
    parser.add_argument(
        "--allow-tbc",
        action="store_true",
        help="Allow unresolved [TO BE CONFIRMED] / [CẦN XÁC NHẬN] markers during early discovery drafts.",
    )
    args = parser.parse_args()

    exit_code = 0
    for raw in args.files:
        path = Path(raw)
        if not path.exists():
            print(f"[FAIL] {path}: File not found.")
            exit_code = 1
            continue
        summary, errors = validate_srs_text(path.read_text(encoding="utf-8"), allow_tbc=args.allow_tbc)
        if errors:
            exit_code = 1
            print(f"[FAIL] {path}")
            for err in errors:
                print(f"   - {err}")
        else:
            print(
                f"[PASS] {path} (SYS={summary['sys_count']}, CRON={summary['cron_count']}, "
                f"metrics={summary['metric_count']}, TBC={summary['tbc_count']})"
            )
    return exit_code


if __name__ == "__main__":
    sys.exit(main())
