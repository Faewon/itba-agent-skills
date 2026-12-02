#!/usr/bin/env python3
"""
Deterministic Validator for ITBA Stakeholder Register & Scope Markdown Artifacts.

Checks:
1. Presence of a Stakeholder Register Markdown table (>= 8 pipe columns; 10-column standard).
2. Strategy Owner / Nguoi thuc thi column contains ONLY project delivery roles
   (PM, BA, Tech Lead, Solution Architect, Scrum Master) and NEVER client,
   customer, sponsor, executive, or vendor roles.
3. Presence of both In-Scope and Out-of-Scope sections/boundaries.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

SEP_CELL_RE = re.compile(r"^:?-+:?$")

FORBIDDEN_OWNER_RE = re.compile(
    r"(\b(?:client|clients|customer|customers|sponsor|sponsors|ceo|cfo|cto|coo|"
    r"director|end-user|end-users|end\s+user|end\s+users|vendor|partner|"
    r"product\s+owner|po)\b|"
    r"khách\s+hàng|nhà\s+tài\s+trợ|ban\s+giám\s+đốc|giám\s+đốc|"
    r"người\s+dùng\s+cuối|đối\s+tác|chủ\s+đầu\s+tư|客户|发起人|赞助人|总监|最终用户|供应商|合作伙伴|顧客|スポンサー|エンドユーザー|ベンダー|取引先)",
    re.IGNORECASE,
)

DELIVERY_OWNER_RE = re.compile(
    r"(?:\b(pm|project\s+manager|ba|itba|business\s+analyst|tech\s+lead|"
    r"technical\s+lead|solution\s+architect|sa|scrum\s+master|sm|qa\s+lead|delivery)\b|"
    r"项目经理|业务分析师|技术负责人|架构师|プロジェクトマネージャー|ビジネスアナリスト|テックリード)",
    re.IGNORECASE,
)

IN_SCOPE_RE = re.compile(r"(in-scope|in\s+scope|trong\s+phạm\s+vi|范围内|项目范围内|スコープ内|対象範囲内)", re.IGNORECASE)
OUT_SCOPE_RE = re.compile(r"(out-of-scope|out\s+of\s+scope|ngoài\s+phạm\s+vi|范围外|项目范围外|スコープ外|対象外)", re.IGNORECASE)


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


def is_stakeholder_header(headers: list[str]) -> bool:
    joined = " | ".join(h.lower() for h in headers)
    has_role = any(k in joined for k in ("role", "vai trò", "stakeholder", "bên liên quan", "干系人", "角色", "ステークホルダー", "役割"))
    has_matrix_or_owner = any(
        k in joined
        for k in (
            "power",
            "interest",
            "strategy owner",
            "mức độ ảnh hưởng",
            "mức độ quan tâm",
            "người thực thi",
            "chiến lược",
            "影响力",
            "关注度",
            "策略负责人",
            "影響度",
            "関心度",
            "戦略担当",
            "対策担当",
        )
    )
    # Exclude reference column-definition meta-tables (# | Column | Authoring Rule)
    is_meta = len(headers) <= 4 and ("authoring rule" in joined or "quy tắc" in joined)
    return has_role and has_matrix_or_owner and not is_meta


def find_owner_col_index(headers: list[str]) -> int | None:
    for idx, h in enumerate(headers):
        hl = h.lower()
        if any(k in hl for k in ("strategy owner", "người thực thi", "策略负责人", "执行负责人", "戦略担当", "対策担当")):
            return idx
    for idx, h in enumerate(headers):
        hl = h.lower()
        if any(k in hl for k in ("owner", "phụ trách chiến lược", "负责人", "担当者", "責任者")):
            return idx
    return None


def validate_stakeholder_doc(text: str) -> list[str]:
    errors: list[str] = []
    tables = parse_markdown_tables(text)

    candidate_tables = [(h, r) for (h, r) in tables if is_stakeholder_header(h)]
    wide_tables = [(h, r) for (h, r) in candidate_tables if len(h) >= 8]

    if not wide_tables:
        if candidate_tables:
            cols = max(len(h) for h, _ in candidate_tables)
            errors.append(
                f"Stakeholder Register table has only {cols} columns; requires >= 8 pipe columns (10-column ITBA standard)."
            )
        else:
            errors.append(
                "Missing 10-column Stakeholder Register Markdown table (requires >= 8 pipe columns with Role, Power/Interest, and Strategy Owner)."
            )
    else:
        headers, rows = wide_tables[0]
        if not rows:
            errors.append("Stakeholder Register table contains 0 data rows.")

        owner_idx = find_owner_col_index(headers)
        if owner_idx is None:
            errors.append(
                "Stakeholder Register table is missing the 'Strategy Owner' / 'Người thực thi chiến lược' column."
            )
        else:
            for r_idx, row in enumerate(rows, start=1):
                if owner_idx >= len(row):
                    errors.append(f"Row {r_idx} in Stakeholder Register is missing the Strategy Owner cell.")
                    continue
                owner_val = row[owner_idx].strip().strip("`* ")
                if not owner_val:
                    errors.append(f"Row {r_idx} has an empty Strategy Owner / Người thực thi cell.")
                    continue
                bad_match = FORBIDDEN_OWNER_RE.search(owner_val)
                if bad_match:
                    errors.append(
                        f"Row {r_idx} Strategy Owner '{owner_val}' assigns forbidden non-delivery role "
                        f"('{bad_match.group(0)}'). Only project delivery roles (PM, BA, Tech Lead) are permitted."
                    )
                elif not DELIVERY_OWNER_RE.search(owner_val):
                    errors.append(
                        f"Row {r_idx} Strategy Owner '{owner_val}' must specify a delivery team role (e.g., PM, BA, Tech Lead)."
                    )

    if not IN_SCOPE_RE.search(text):
        errors.append("Missing In-Scope ('In-Scope' / 'Trong phạm vi') boundary section.")
    if not OUT_SCOPE_RE.search(text):
        errors.append("Missing Out-of-Scope ('Out-of-Scope' / 'Ngoài phạm vi') boundary section.")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Validate ITBA Stakeholder Register (10-column standard, Strategy Owner delivery-role check) and In/Out Scope boundaries."
    )
    parser.add_argument(
        "files",
        nargs="+",
        help="One or more Markdown (.md) files containing a Stakeholder Register and Scope definition.",
    )
    args = parser.parse_args()

    total_errors = 0
    for raw_path in args.files:
        path = Path(raw_path)
        if not path.exists():
            print(f"[FAIL] File not found: {path}")
            total_errors += 1
            continue
        errs = validate_stakeholder_doc(path.read_text(encoding="utf-8"))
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
