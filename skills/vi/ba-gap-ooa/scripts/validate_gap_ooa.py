#!/usr/bin/env python3
"""
Deterministic Validator for ITBA 5-Dimension GAP Analysis & OOA Markdown Artifacts.

Checks:
1. Presence of GAP-xx IDs and coverage across all 5 mandatory GAP dimensions:
   - Process / Quy trình
   - System / Hệ thống
   - Data / Dữ liệu
   - Integration / Tích hợp
   - People & Operations (Training) / Con người & Vận hành (Đào tạo)
2. Presence of an OOA Domain Objects section/table containing BOTH
   Attributes (Thuộc tính) and Methods/Behaviors (Hành vi / Phương thức) with
   non-empty values, plus explicit Actor distinction.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

SEP_CELL_RE = re.compile(r"^:?-+:?$")
GAP_ID_RE = re.compile(r"\bGAP-\d+\b")

DIMENSIONS: list[tuple[str, re.Pattern[str]]] = [
    ("Process / Quy trình", re.compile(r"(\bprocess\b|quy\s+trình|流程|プロセス)", re.IGNORECASE)),
    ("System / Hệ thống", re.compile(r"(\bsystem\b|\bfeatures?\b|hệ\s+thống|chức\s+năng|系统|功能|システム|機能)", re.IGNORECASE)),
    ("Data / Dữ liệu", re.compile(r"(\bdata\b|dữ\s+liệu|数据|データ)", re.IGNORECASE)),
    ("Integration / Tích hợp", re.compile(r"(\bintegrations?\b|tích\s+hợp|集成|接口|連携)", re.IGNORECASE)),
    (
        "People & Operations / Vận hành & Đào tạo",
        re.compile(r"(\bpeople\b|\boperations?\b|\bops\b|\btraining\b|con\s+người|vận\s+hành|đào\s+tạo|人员|运营|运维|培训|人員|運用|教育|トレーニング)", re.IGNORECASE),
    ),
]

ACTOR_RE = re.compile(r"(\bactors?\b|tác\s+nhân|参与者|角色|アクター)", re.IGNORECASE)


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


def find_gap_table(tables: list[tuple[list[str], list[list[str]]]]) -> tuple[list[str], list[list[str]], int | None] | None:
    for headers, rows in tables:
        joined = " | ".join(h.lower() for h in headers)
        has_gap = any(k in joined for k in ("gap", "khoảng cách", "as-is", "hiện trạng", "差距", "现状", "ギャップ", "現行"))
        has_dim = any(k in joined for k in ("dimension", "khía cạnh", "trục", "category", "nhóm", "维度", "类别", "観点", "領域"))
        if has_gap and (has_dim or "to-be" in joined or "mục tiêu" in joined or "目标" in joined or "将来" in joined):
            dim_idx = None
            for idx, h in enumerate(headers):
                hl = h.lower()
                if any(k in hl for k in ("dimension", "khía cạnh", "trục", "category", "nhóm", "维度", "类别", "観点", "領域")):
                    dim_idx = idx
                    break
            return headers, rows, dim_idx
    return None


def find_ooa_table(
    tables: list[tuple[list[str], list[list[str]]]],
) -> tuple[list[str], list[list[str]], int | None, int | None] | None:
    best_partial: tuple[list[str], list[list[str]], int | None, int | None] | None = None
    for headers, rows in tables:
        obj_idx = None
        attr_idx = None
        meth_idx = None
        for idx, h in enumerate(headers):
            hl = h.lower()
            if obj_idx is None and any(k in hl for k in ("object", "đối tượng", "entity", "thực thể", "对象", "实体", "オブジェクト", "エンティティ")):
                # Avoid matching 'Object & Method' mapping table where first col is Candidate ID
                if "method" not in hl and "phương thức" not in hl and "方法" not in hl and "メソッド" not in hl:
                    obj_idx = idx
            if attr_idx is None and any(k in hl for k in ("attribute", "thuộc tính", "属性")):
                attr_idx = idx
            if meth_idx is None and any(
                k in hl for k in ("method", "behavior", "behaviour", "hành vi", "phương thức", "方法", "行为", "メソッド", "振る舞い")
            ):
                meth_idx = idx
        if obj_idx is not None and attr_idx is not None and meth_idx is not None:
            return headers, rows, attr_idx, meth_idx
        if obj_idx is not None and (attr_idx is not None or meth_idx is not None):
            best_partial = (headers, rows, attr_idx, meth_idx)
    return best_partial


def validate_gap_ooa_doc(text: str) -> list[str]:
    errors: list[str] = []
    tables = parse_markdown_tables(text)

    if not GAP_ID_RE.search(text):
        errors.append("Missing traceable GAP IDs matching 'GAP-xx' (e.g., GAP-01).")

    gap_tbl = find_gap_table(tables)
    if gap_tbl is None:
        errors.append(
            "Missing 5-Dimension GAP Analysis Markdown table (expected GAP ID, Dimension, As-Is, To-Be, Identified Gap, Proposed Action)."
        )
        dim_corpus = text
    else:
        _, gap_rows, dim_idx = gap_tbl
        if not gap_rows:
            errors.append("GAP Analysis table contains 0 data rows.")
        if dim_idx is not None:
            dim_corpus = "\n".join(row[dim_idx] for row in gap_rows if dim_idx < len(row))
        else:
            dim_corpus = "\n".join(" | ".join(row) for row in gap_rows)

    missing_dims = [label for label, pat in DIMENSIONS if not pat.search(dim_corpus)]
    if missing_dims:
        errors.append(
            "GAP Analysis is missing coverage for mandatory dimension(s): " + ", ".join(missing_dims) + "."
        )

    ooa_tbl = find_ooa_table(tables)
    if ooa_tbl is None:
        errors.append(
            "Missing OOA Domain Objects Markdown table defining Object, Attributes ('Thuộc tính'), and Methods/Behaviors ('Hành vi / Phương thức')."
        )
    else:
        _, ooa_rows, attr_idx, meth_idx = ooa_tbl
        if attr_idx is None:
            errors.append("OOA Domain Objects table is missing the 'Attributes' ('Thuộc tính') column.")
        if meth_idx is None:
            errors.append(
                "OOA Domain Objects table is missing the 'Methods / Behaviors' ('Hành vi / Phương thức') column."
            )
        if not ooa_rows:
            errors.append("OOA Domain Objects table contains 0 data rows.")
        elif attr_idx is not None and meth_idx is not None:
            for r_idx, row in enumerate(ooa_rows, start=1):
                obj_name = row[0].strip() if row else f"Row {r_idx}"
                attr_val = row[attr_idx].strip().strip("`*-— ") if attr_idx < len(row) else ""
                meth_val = row[meth_idx].strip().strip("`*-— ") if meth_idx < len(row) else ""
                if not attr_val:
                    errors.append(f"OOA Object '{obj_name}' (row {r_idx}) has empty Attributes.")
                if not meth_val:
                    errors.append(f"OOA Object '{obj_name}' (row {r_idx}) has empty Methods / Behaviors.")

    if not ACTOR_RE.search(text):
        errors.append("Missing 'Actors' ('Tác nhân') section or column separating external Actors from Domain Objects.")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Validate ITBA GAP Analysis (all 5 dimensions) and OOA Domain Objects (Attributes + Methods/Behaviors + Actors)."
    )
    parser.add_argument(
        "files",
        nargs="+",
        help="One or more Markdown (.md) GAP & OOA specification files to validate.",
    )
    args = parser.parse_args()

    total_errors = 0
    for raw_path in args.files:
        path = Path(raw_path)
        if not path.exists():
            print(f"[FAIL] File not found: {path}")
            total_errors += 1
            continue
        errs = validate_gap_ooa_doc(path.read_text(encoding="utf-8"))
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
