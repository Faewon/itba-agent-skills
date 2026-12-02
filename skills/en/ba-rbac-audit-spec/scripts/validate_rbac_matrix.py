#!/usr/bin/env python3
"""
Deterministic RBAC/ABAC, SoD (4-Eyes Maker-Checker), Notification & Audit Spec Validator.

Checks governance specification Markdown (.md) files (EN & VI) for:
1. Valid RBAC permission table containing Role, Resource, Create/Initiate (Maker),
   and Approve/Authorize (Checker) columns.
2. Segregation of Duties (SoD) violations: flags any non-System human role row that has BOTH
   `Create/Initiate` AND `Approve/Authorize` enabled on a resource unless an explicit
   `SOD_OVERRIDE:` / `NGOẠI_LỆ_SOD:` justification is documented on that row.
3. Multi-Channel Notification Matrix (`EVT-xx`) presence with fallback channel specification.
4. Immutable Audit Trail section with PII masking (`masked` / `che giấu`) and WORM/retention policy.

Usage:
  python3 scripts/validate_rbac_matrix.py templates/rbac-notification-audit-template.md
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

AFFIRMATIVE_RE = re.compile(
    r"^(?:(?:yes|y|true|allow|allowed|x|có|cho phép)\b|✓|✔|✅|是|允许|可|○|〇|はい)", re.IGNORECASE
)
SYSTEM_ROLE_RE = re.compile(r"(?:\b(?:system|cron|batch|worker|daemon|hệ thống)\b|系统|定时任务|システム|バッチ)", re.IGNORECASE)
SOD_OVERRIDE_RE = re.compile(r"(?:SOD_OVERRIDE|NGOẠI_LỆ_SOD|NGOAI_LE_SOD|SOD例外|SOD_例外)\s*[:：]", re.IGNORECASE)

CREATE_COL_RE = re.compile(
    r"(?:Create|Initiate|Maker|Tạo|Khởi tạo|创建|发起|经办|作成|起票)", re.IGNORECASE
)
APPROVE_COL_RE = re.compile(
    r"(?:Approve|Authorize|Checker|Phê duyệt|Duyệt|审批|复核|授权|承認|決裁)", re.IGNORECASE
)
ROLE_COL_RE = re.compile(r"(?:^Role$|\bRole\b|Vai trò|角色|ロール|役割)", re.IGNORECASE)

EVT_ID_RE = re.compile(r"\bEVT-\d+\b")
FALLBACK_RE = re.compile(r"(?:\b(?:Fallback|Dự phòng|Kênh phụ)\b|备用渠道|降级渠道|代替チャネル|フォールバック)", re.IGNORECASE)
AUDIT_PII_RE = re.compile(
    r"(?:mask|masked|redact|PII|che giấu|ẩn thông tin|脱敏|掩码|マスキング|秘匿)", re.IGNORECASE
)
RETENTION_RE = re.compile(
    r"(?:WORM|append[- ]only|immutable|\b\d+\s*(?:years?|năm)\b|\d+\s*年|bất biến|lưu trữ|不可篡改|保留|改ざん不可|保存期間)",
    re.IGNORECASE,
)
TBC_RE = re.compile(r"\[(?:TO BE CONFIRMED|CẦN XÁC NHẬN|待确认|要確認)\]", re.IGNORECASE)


def _split_md_row(line: str) -> list[str]:
    stripped = line.strip()
    if stripped.startswith("|"):
        stripped = stripped[1:]
    if stripped.endswith("|"):
        stripped = stripped[:-1]
    return [cell.strip() for cell in stripped.split("|")]


def _parse_markdown_tables(lines: list[str]) -> list[tuple[int, list[str], list[tuple[int, list[str]]]]]:
    """Return list of (header_line_no, header_cells, [(row_line_no, row_cells), ...])."""
    tables = []
    i = 0
    while i < len(lines) - 1:
        cur = lines[i].strip()
        nxt = lines[i + 1].strip()
        if cur.startswith("|") and nxt.startswith("|") and re.search(r"^\|\s*:?-{2,}", nxt):
            headers = _split_md_row(cur)
            header_ln = i + 1
            i += 2
            rows: list[tuple[int, list[str]]] = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append((i + 1, _split_md_row(lines[i])))
                i += 1
            tables.append((header_ln, headers, rows))
            continue
        i += 1
    return tables


def validate_rbac_text(text: str, allow_tbc: bool = False) -> tuple[dict, list[str]]:
    errors: list[str] = []
    lines = text.splitlines()

    tbc_hits = TBC_RE.findall(text)
    if tbc_hits and not allow_tbc:
        errors.append(
            f"Found {len(tbc_hits)} unresolved '[TO BE CONFIRMED]' / '[CẦN XÁC NHẬN]' marker(s). "
            "Resolve before baseline sign-off or pass --allow-tbc."
        )

    tables = _parse_markdown_tables(lines)
    rbac_rows_checked = 0
    sod_violations = 0
    found_rbac_table = False

    for _, headers, rows in tables:
        role_idx = next((idx for idx, h in enumerate(headers) if ROLE_COL_RE.search(h)), None)
        create_idx = next((idx for idx, h in enumerate(headers) if CREATE_COL_RE.search(h)), None)
        approve_idx = next((idx for idx, h in enumerate(headers) if APPROVE_COL_RE.search(h)), None)

        if role_idx is None or create_idx is None or approve_idx is None:
            continue

        found_rbac_table = True
        res_idx = 1 if role_idx == 0 and len(headers) > 1 else 0

        for row_ln, cells in rows:
            if max(role_idx, create_idx, approve_idx) >= len(cells):
                continue
            rbac_rows_checked += 1
            role_val = cells[role_idx]
            res_val = cells[res_idx] if res_idx < len(cells) else "<resource>"
            create_val = cells[create_idx]
            approve_val = cells[approve_idx]
            full_row_str = " | ".join(cells)

            if SYSTEM_ROLE_RE.search(role_val):
                continue

            can_create = bool(AFFIRMATIVE_RE.search(create_val))
            can_approve = bool(AFFIRMATIVE_RE.search(approve_val))

            if can_create and can_approve and not SOD_OVERRIDE_RE.search(full_row_str):
                sod_violations += 1
                errors.append(
                    f"Line {row_ln} [SoD Violation]: Role '{role_val}' on resource '{res_val}' has BOTH "
                    f"Create/Initiate ('{create_val}') AND Approve/Authorize ('{approve_val}') enabled. "
                    "Split into Maker vs. Checker roles or document 'SOD_OVERRIDE: <reason>'."
                )

    if not found_rbac_table:
        errors.append(
            "Missing RBAC Permission Matrix table with Role, Create/Initiate (Maker), and Approve/Authorize (Checker) columns."
        )

    evt_ids = sorted(set(EVT_ID_RE.findall(text)))
    if not evt_ids:
        errors.append("Missing Multi-Channel Notification Matrix entries ('EVT-01', etc.).")
    if not FALLBACK_RE.search(text):
        errors.append("Notification Matrix is missing explicit Fallback / Dự phòng channel rules.")

    if not AUDIT_PII_RE.search(text):
        errors.append("Audit Log section is missing PII masking / redaction rules.")
    if not RETENTION_RE.search(text):
        errors.append("Audit Log section is missing immutable WORM / multi-year retention specification.")

    summary = {
        "rbac_rows": rbac_rows_checked,
        "sod_violations": sod_violations,
        "events": evt_ids,
    }
    return summary, errors


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Validate RBAC/ABAC Matrix, 4-Eyes SoD, Notification Matrix, and Audit Log specs."
    )
    parser.add_argument("files", nargs="+", help="Path(s) to RBAC/Audit Markdown (.md) file(s)")
    parser.add_argument(
        "--allow-tbc",
        action="store_true",
        help="Allow unresolved [TO BE CONFIRMED] / [CẦN XÁC NHẬN] markers during discovery.",
    )
    args = parser.parse_args()

    exit_code = 0
    for raw in args.files:
        path = Path(raw)
        if not path.exists():
            print(f"[FAIL] {path}: File not found.")
            exit_code = 1
            continue
        summary, errors = validate_rbac_text(
            path.read_text(encoding="utf-8"), allow_tbc=args.allow_tbc
        )
        if errors:
            exit_code = 1
            print(f"[FAIL] {path}")
            for err in errors:
                print(f"   - {err}")
        else:
            print(
                f"[PASS] {path} (rbac_rows={summary['rbac_rows']}, "
                f"sod_violations={summary['sod_violations']}, events={len(summary['events'])})"
            )
    return exit_code


if __name__ == "__main__":
    sys.exit(main())
