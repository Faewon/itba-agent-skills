#!/usr/bin/env python3
"""
Deterministic Validator for BABOK v3 Risk Analysis & RAID Registers (EN/VI/ZH/JA).
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

RSK_RE = re.compile(r"\bRSK-\d+\b")
ASM_RE = re.compile(r"\bASM-\d+\b")
CON_RE = re.compile(r"\bCON-\d+\b")
TOLERANCE_RE = re.compile(
    r"(?:risk\s+tolerance|ngưỡng\s+chấp\s+nhận\s+rủi\s+ro|khẩu\s+vị\s+rủi\s+ro|风险容忍|风险承受|リスク許容)",
    re.IGNORECASE,
)
VALID_TREATMENTS = (
    "avoid", "transfer", "mitigate", "accept", "increase",
    "tránh", "chuyển giao", "giảm thiểu", "chấp nhận", "tăng cường",
    "规避", "转移", "缓解", "接受", "增强",
    "回避", "転嫁", "低減", "受容", "強化",
)
SEP_RE = re.compile(r"^:?-+:?$")


def split_row(line: str) -> list[str]:
    return [c.strip() for c in line.strip().strip("|").split("|")]


def parse_tables(text: str) -> list[tuple[list[str], list[list[str]]]]:
    tables = []
    lines = text.splitlines()
    i = 0
    while i < len(lines) - 1:
        if "|" in lines[i] and "|" in lines[i + 1]:
            h = split_row(lines[i])
            sep = split_row(lines[i + 1])
            if len(h) >= 4 and len(h) == len(sep) and all(SEP_RE.match(c.replace(" ", "")) for c in sep):
                rows = []
                j = i + 2
                while j < len(lines) and lines[j].strip().startswith("|"):
                    rows.append(split_row(lines[j]))
                    j += 1
                tables.append((h, rows))
                i = j
                continue
        i += 1
    return tables


def validate_risk_doc(path: Path) -> list[str]:
    if not path.is_file():
        return [f"File not found: {path}"]
    text = path.read_text(encoding="utf-8")
    errors: list[str] = []

    if not TOLERANCE_RE.search(text):
        errors.append("Missing explicit 'Risk Tolerance' threshold statement.")
    if not RSK_RE.search(text):
        errors.append("Missing traceable risk identifiers ('RSK-xx').")

    risk_tbl = None
    for headers, rows in parse_tables(text):
        hl = [h.lower() for h in headers]
        has_l = any(any(k in h for k in ("likelihood", "probability", "xác suất", "khả năng", "可能性", "概率", "発生確率")) for h in hl)
        has_t = any(any(k in h for k in ("treatment", "biện pháp", "xử lý", "应对", "处理", "対応", "対策")) for h in hl)
        has_o = any(any(k in h for k in ("owner", "chủ sở hữu", "phụ trách", "负责人", "担当者")) for h in hl)
        if has_l and has_t and has_o:
            risk_tbl = (hl, rows)
            break

    if not risk_tbl:
        errors.append("Missing Risk Register table with Likelihood, Impact, Exposure, Treatment, and Owner columns.")
    else:
        hl, rows = risk_tbl
        l_idx = next((i for i, h in enumerate(hl) if any(k in h for k in ("likelihood", "probability", "xác suất", "khả năng", "可能性", "概率", "発生確率"))), None)
        i_idx = next((i for i, h in enumerate(hl) if any(k in h for k in ("impact", "tác động", "影响", "影響度"))), None)
        e_idx = next((i for i, h in enumerate(hl) if any(k in h for k in ("exposure", "score", "mức độ", "điểm", "敞口", "评分", "スコア", "エクスポージャー"))), None)
        t_idx = next((i for i, h in enumerate(hl) if any(k in h for k in ("treatment", "biện pháp", "xử lý", "应对", "处理", "対応", "対策"))), None)
        o_idx = next((i for i, h in enumerate(hl) if any(k in h for k in ("owner", "chủ sở hữu", "phụ trách", "负责人", "担当者"))), None)
        if not rows:
            errors.append("Risk Register table contains 0 rows.")
        for r_i, row in enumerate(rows, 1):
            if t_idx is not None and t_idx < len(row):
                t_val = row[t_idx].strip().strip("`*_ ").lower()
                if not any(v in t_val for v in VALID_TREATMENTS):
                    errors.append(f"Row {r_i} has invalid BABOK Risk Treatment '{row[t_idx]}' (expected Avoid/Transfer/Mitigate/Accept/Increase).")
            if o_idx is not None:
                owner = row[o_idx].strip().strip("`*_ -—") if o_idx < len(row) else ""
                if not owner or owner.upper() in ("TBD", "N/A"):
                    errors.append(f"Row {r_i} is missing a named Risk Owner.")
            if l_idx is not None and i_idx is not None and e_idx is not None and max(l_idx, i_idx, e_idx) < len(row):
                ml = re.search(r"\d+", row[l_idx])
                mi = re.search(r"\d+", row[i_idx])
                me = re.search(r"\d+", row[e_idx])
                if ml and mi and me and int(ml.group()) * int(mi.group()) != int(me.group()):
                    errors.append(f"Row {r_i} Exposure math mismatch: {ml.group()} x {mi.group()} != {me.group()}.")

    if not ASM_RE.search(text):
        errors.append("Missing Assumptions log ('ASM-xx').")
    if not CON_RE.search(text):
        errors.append("Missing Constraints log ('CON-xx').")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate a BABOK v3 Risk Analysis & RAID Register Markdown file.")
    parser.add_argument("path", help="Path to Risk Register Markdown file")
    args = parser.parse_args()
    errs = validate_risk_doc(Path(args.path))
    if errs:
        for e in errs:
            print(f"[FAIL] {e}")
        return 1
    print(f"[PASS] {args.path} — Risk Register validation passed with 0 errors.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
