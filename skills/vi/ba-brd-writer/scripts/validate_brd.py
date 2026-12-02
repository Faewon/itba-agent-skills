#!/usr/bin/env python3
"""
Deterministic Validator for ITBA Business Requirements Documents (BRD).

Checks:
1. Presence of traceable requirement IDs: OBJ-xx, BR-xx, FR-xx, and NFR-xx.
2. MoSCoW prioritization discipline: every FR-xx row must declare a valid
   MoSCoW level, and 'Must' items must NOT exceed 70% of total FR rows.
3. Quantified NFR discipline: flags NFR-xx rows containing vague adjectives
   (fast, user-friendly, nhanh, dễ dùng, bảo mật cao...) without concrete
   metrics, or lacking measurable numeric/technical metrics altogether.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

SEP_CELL_RE = re.compile(r"^:?-+:?$")

OBJ_ID_RE = re.compile(r"\bOBJ-\d+\b")
BR_ID_RE = re.compile(r"\bBR-\d+\b")
FR_ID_RE = re.compile(r"\bFR-\d+\b")
NFR_ID_RE = re.compile(r"\bNFR-\d+\b")

MOSCOW_MUST_RE = re.compile(r"^\s*(?:m\s*[-–—:]\s*)?must(?:\s+have)?\s*$", re.IGNORECASE)
MOSCOW_OTHER_RE = re.compile(
    r"^\s*(?:[scw]\s*[-–—:]\s*)?(?:should(?:\s+have)?|could(?:\s+have)?|won['’]?t(?:\s+have)?|wont(?:\s+have)?)\s*$",
    re.IGNORECASE,
)

VAGUE_NFR_RE = re.compile(
    r"(\b(?:fast|quick|quickly|user-friendly|easy\s+to\s+use|high\s+security|highly\s+secure|"
    r"always\s+available|smooth|seamless|good\s+performance)\b|"
    r"chạy\s+nhanh|phản\s+hồi\s+nhanh|\bnhanh\b|dễ\s+dùng|thân\s+thiện|bảo\s+mật\s+cao|"
    r"chịu\s+tải\s+tốt|luôn\s+hoạt\s+động|mượt\s+mà|"
    r"快速|响应快|易用|用户友好|高安全|始终可用|流畅|"
    r"高速|使いやすい|高セキュリティ|常に稼働|スムーズ)",
    re.IGNORECASE,
)

QUANTIFIED_METRIC_RE = re.compile(
    r"(\d+(?:[.,]\d+)?\s*(?:%|ms|s|sec|seconds?|giây|min|minutes?|phút|h|hr|hrs|hours?|giờ|24h|"
    r"ccu|tps|rps|qps|mb|gb|tb|kbps|mbps|days?|ngày|years?|năm)\b|"
    r"\d+(?:[.,]\d+)?\s*(?:毫秒|秒|分钟|小时|天|年|ミリ秒|分|時間|日)|"
    r"(?:<=|>=|<|>)\s*\d+(?:[.,]\d+)?|"
    r"\bp9[059]\b|"
    r"\b(?:AES-\d+|TLS\s*1\.\d|SHA-\d+|RSA-\d+|JWT|OAuth\s*2(?:\.0)?|mTLS|RBAC|"
    r"RPO|RTO|Idempotency(?:\s+Key)?|Audit\s+Log|WCAG\s*2\.\d)\b)",
    re.IGNORECASE,
)


def split_md_row(line: str) -> list[str]:
    stripped = line.strip()
    if stripped.startswith("|"):
        stripped = stripped[1:]
    if stripped.endswith("|"):
        stripped = stripped[:-1]
    return [cell.strip() for cell in stripped.split("|")]


def is_separator_row(cells: list[str]) -> bool:
    return len(cells) >= 2 and all(SEP_CELL_RE.match(c.replace(" ", "")) for c in cells)


def parse_markdown_tables(text: str) -> list[tuple[list[str], list[list[str]]]]:
    tables: list[tuple[list[str], list[list[str]]]] = []
    lines = text.splitlines()
    i = 0
    while i < len(lines) - 1:
        if "|" in lines[i] and "|" in lines[i + 1]:
            headers = split_md_row(lines[i])
            sep = split_md_row(lines[i + 1])
            if len(headers) >= 2 and len(headers) == len(sep) and is_separator_row(sep):
                rows: list[list[str]] = []
                j = i + 2
                while j < len(lines) and "|" in lines[j] and lines[j].strip().startswith("|"):
                    row_cells = split_md_row(lines[j])
                    if not is_separator_row(row_cells):
                        rows.append(row_cells)
                    j += 1
                tables.append((headers, rows))
                i = j
                continue
        i += 1
    return tables


def classify_moscow_from_row(cells: list[str], priority_idx: int | None) -> str | None:
    candidates = [cells[priority_idx]] if (priority_idx is not None and priority_idx < len(cells)) else cells
    for raw in candidates:
        cleaned = raw.strip().strip("`*_ ")
        if MOSCOW_MUST_RE.match(cleaned):
            return "MUST"
        if MOSCOW_OTHER_RE.match(cleaned):
            return "OTHER"
    return None


def validate_brd_doc(text: str) -> list[str]:
    errors: list[str] = []

    for prefix, pat in (
        ("OBJ-xx", OBJ_ID_RE),
        ("BR-xx", BR_ID_RE),
        ("FR-xx", FR_ID_RE),
        ("NFR-xx", NFR_ID_RE),
    ):
        if not pat.search(text):
            errors.append(f"Missing required traceable ID prefix '{prefix}' in BRD.")

    tables = parse_markdown_tables(text)

    # Validate FR MoSCoW distribution across FR tables
    fr_rows_found: list[tuple[str, str | None]] = []
    for headers, rows in tables:
        priority_idx = None
        for idx, h in enumerate(headers):
            hl = h.lower()
            if any(k in hl for k in ("moscow", "priority", "ưu tiên", "mức ưu tiên", "优先级", "優先度")):
                priority_idx = idx
                break
        for row in rows:
            if not row:
                continue
            m = FR_ID_RE.search(row[0])
            if m:
                fr_id = m.group(0)
                prio = classify_moscow_from_row(row, priority_idx)
                fr_rows_found.append((fr_id, prio))

    # Fallback to bullet FR lines if not formatted as a table
    if not fr_rows_found:
        for line in text.splitlines():
            if line.strip().startswith("|"):
                continue
            m = re.match(r"^\s*[-*]\s*`?(FR-\d+)`?\b(.*)$", line)
            if m:
                fr_id, rest = m.group(1), m.group(2)
                if re.search(r"\bmust(?:\s+have)?\b", rest, re.IGNORECASE):
                    fr_rows_found.append((fr_id, "MUST"))
                elif re.search(r"\b(?:should|could|won['’]?t|wont)\b", rest, re.IGNORECASE):
                    fr_rows_found.append((fr_id, "OTHER"))
                else:
                    fr_rows_found.append((fr_id, None))

    if not fr_rows_found:
        errors.append("No structured FR-xx table rows or bullet items found to evaluate MoSCoW prioritization.")
    else:
        missing_prio = [fid for fid, prio in fr_rows_found if prio is None]
        if missing_prio:
            errors.append(
                f"FR row(s) missing valid MoSCoW priority (Must/Should/Could/Won't): {', '.join(missing_prio)}."
            )
        must_count = sum(1 for _, prio in fr_rows_found if prio == "MUST")
        total_fr = len(fr_rows_found)
        if total_fr > 0 and (must_count / total_fr) > 0.70:
            pct = (must_count / total_fr) * 100
            errors.append(
                f"MoSCoW inflation detected: {must_count}/{total_fr} ({pct:.0f}%) of FR rows are 'Must' "
                f"(exceeds 70% MVP ceiling; rebalance non-critical items to Should/Could/Won't)."
            )

    # Validate NFR quantification & reject vague NFR statements
    nfr_entries: list[tuple[str, str]] = []
    for _, rows in tables:
        for row in rows:
            if not row:
                continue
            m = NFR_ID_RE.search(row[0])
            if m:
                nfr_entries.append((m.group(0), " | ".join(row[1:])))

    if not nfr_entries:
        for line in text.splitlines():
            if line.strip().startswith("|"):
                continue
            m = re.match(r"^\s*[-*]\s*`?(NFR-\d+)`?\b(.*)$", line)
            if m:
                nfr_entries.append((m.group(1), m.group(2)))

    for nfr_id, body in nfr_entries:
        has_metric = bool(QUANTIFIED_METRIC_RE.search(body))
        vague_match = VAGUE_NFR_RE.search(body)
        if vague_match and not has_metric:
            errors.append(
                f"{nfr_id} contains vague requirement wording ('{vague_match.group(0)}') without measurable numeric or security metrics."
            )
        elif not has_metric:
            errors.append(
                f"{nfr_id} lacks quantified metrics (e.g., %, ms, s, CCU, TPS, AES-256, TLS 1.3, RPO, RTO, Idempotency Key)."
            )

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Validate ITBA BRD Markdown files: OBJ/BR/FR/NFR IDs, <=70% MoSCoW Must ceiling, and quantified NFR metrics."
    )
    parser.add_argument(
        "files",
        nargs="+",
        help="One or more Markdown (.md) BRD files to validate.",
    )
    args = parser.parse_args()

    total_errors = 0
    for raw_path in args.files:
        path = Path(raw_path)
        if not path.exists():
            print(f"[FAIL] File not found: {path}")
            total_errors += 1
            continue
        errs = validate_brd_doc(path.read_text(encoding="utf-8"))
        if errs:
            total_errors += len(errs)
            print(f"[FAIL] {path}")
            for err in errs:
                print(f"   - {err}")
        else:
            print(f"[PASS] {path}")

    return 1 if total_errors else 0


if __name__ == "__main__":
    sys.exit(main())
