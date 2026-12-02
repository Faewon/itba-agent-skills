#!/usr/bin/env python3
"""
Deterministic Validator for BABOK v3 Business Cases, Design Options & Financial Analysis (EN/VI/ZH/JA).
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

OPT_RE = re.compile(r"\bOPT-\d+\b")
BASELINE_RE = re.compile(
    r"(?:do\s+nothing|status\s+quo|baseline|không\s+làm\s+gì|giữ\s+nguyên\s+hiện\s+trạng|维持现状|不做变更|現状維持|何もしない)",
    re.IGNORECASE,
)
REC_RE = re.compile(
    r"(?:recommended\s+option|solution\s+recommendation|recommendation|khuyến\s+nghị|đề\s+xuất\s+giải\s+pháp|推荐方案|方案建议|推奨|ソリューション推奨)",
    re.IGNORECASE,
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
            if len(h) >= 3 and len(h) == len(sep) and all(SEP_RE.match(c.replace(" ", "")) for c in sep):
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


def validate_business_case(path: Path) -> list[str]:
    if not path.is_file():
        return [f"File not found: {path}"]
    text = path.read_text(encoding="utf-8")
    errors: list[str] = []

    opts = sorted(set(OPT_RE.findall(text)))
    if len(opts) < 2:
        errors.append(f"Found only {len(opts)} Design Option(s) ('OPT-xx'); compare at least 2 options plus Do Nothing.")
    if not BASELINE_RE.search(text):
        errors.append("Missing 'Do Nothing' / 'Status Quo' baseline comparison.")

    for metric in ("TCO", "ROI", "NPV", "Payback"):
        if not re.search(rf"\b{metric}\b", text, re.IGNORECASE):
            errors.append(f"Missing required financial analysis metric: '{metric}'.")

    weight_tbl_found = False
    for headers, rows in parse_tables(text):
        hl = [h.lower() for h in headers]
        w_idx = next((idx for idx, h in enumerate(hl) if any(k in h for k in ("weight", "trọng số", "权重", "重み"))), None)
        if w_idx is not None:
            weight_tbl_found = True
            total_w = 0.0
            for row in rows:
                if w_idx < len(row):
                    if row and re.search(r"(?:\btotal\b|tổng|合计|合計)", row[0], re.IGNORECASE):
                        continue
                    m = re.search(r"(\d+(?:\.\d+)?)", row[w_idx])
                    if m:
                        total_w += float(m.group(1))
            if abs(total_w - 100.0) > 0.5:
                errors.append(f"Weighted Decision Matrix weights sum to {total_w:.1f}% (must equal 100%).")
            break
    if not weight_tbl_found:
        errors.append("Missing Weighted Decision Matrix table with a 'Weight (%)' column.")

    if not REC_RE.search(text):
        errors.append("Missing explicit 'Solution Recommendation' section.")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate a BABOK v3 Business Case & Design Options Markdown file.")
    parser.add_argument("path", help="Path to Business Case Markdown file")
    args = parser.parse_args()
    errs = validate_business_case(Path(args.path))
    if errs:
        for e in errs:
            print(f"[FAIL] {e}")
        return 1
    print(f"[PASS] {args.path} — Business Case & Financial Analysis validation passed with 0 errors.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
