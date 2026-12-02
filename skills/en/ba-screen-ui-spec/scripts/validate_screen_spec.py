#!/usr/bin/env python3
"""
Deterministic UI/UX Screen Specification Validator (EN & VI).

Verifies Screen Specification Markdown (.md) files for:
1. At least one `SCR-xx` screen identifier.
2. Explicit coverage of all 5 mandatory UI states:
   - Empty (Trống / Rỗng)
   - Loading (Đang tải / Skeleton)
   - Populated / Success (Có dữ liệu / Thành công)
   - Error (Lỗi)
   - Disabled / Read-Only (Vô hiệu / Chỉ đọc)
3. Field Validation Matrix table containing Mandatory, Length/Format, and Error Message columns.
4. Button / Event Action table referencing debounce/double-click protection and UC-xx/API-xx bindings.

Usage:
  python3 scripts/validate_screen_spec.py templates/screen-spec-template.md
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

SCR_ID_RE = re.compile(r"\bSCR-\d+\b")
TBC_RE = re.compile(r"\[(?:TO BE CONFIRMED|CẦN XÁC NHẬN|待确认|要確認)\]", re.IGNORECASE)

UI_STATE_PATTERNS: dict[str, re.Pattern[str]] = {
    "Empty": re.compile(r"(?:\b(?:Empty|Zero[- ]Data|Trống|Rỗng)\b|空状态|无数据|空状態|データなし)", re.IGNORECASE),
    "Loading": re.compile(r"(?:\b(?:Loading|Skeleton|Shimmer|Đang tải)\b|加载中|骨架屏|読み込み中|ローディング)", re.IGNORECASE),
    "Populated/Success": re.compile(
        r"(?:\b(?:Populated|Success|Nominal|Có dữ liệu|Thành công|Hiển thị dữ liệu)\b|有数据|成功|正常表示|データあり)", re.IGNORECASE
    ),
    "Error": re.compile(r"(?:\b(?:Error|Lỗi)\b|错误|异常|エラー)", re.IGNORECASE),
    "Disabled/Read-Only": re.compile(
        r"(?:\b(?:Disabled|Read[- ]Only|Vô hiệu|Chỉ đọc|Khóa chỉnh sửa)\b|禁用|只读|無効|読み取り専用)", re.IGNORECASE
    ),
}

MANDATORY_COL_RE = re.compile(r"(?:\b(?:Mandatory|Required|Bắt buộc)\b|必填|必须|必須)", re.IGNORECASE)
LEN_FMT_COL_RE = re.compile(
    r"(?:\b(?:Length|Regex|Format|Độ dài|Định dạng)\b|长度|格式|正则|桁数|文字数|形式)", re.IGNORECASE
)
ERR_MSG_COL_RE = re.compile(
    r"(?:Error Message|Thông báo lỗi|Nội dung lỗi|错误提示|错误信息|エラーメッセージ)", re.IGNORECASE
)

ACTION_TABLE_RE = re.compile(
    r"(?:Action ID|BTN-\d+|Mã Hành động|Nút bấm|Button\s*&\s*Event|操作编号|按钮|ボタン|イベント)", re.IGNORECASE
)
DEBOUNCE_RE = re.compile(
    r"(?:debounce|double[- ]click|double[- ]submit|spinner|chống bấm đúp|khóa nút|防抖|防重复提交|防连点|二重送信防止|多重クリック防止|デバウンス)",
    re.IGNORECASE,
)
TARGET_BINDING_RE = re.compile(r"\b(?:UC-\d+|API-\d+)\b")


def _find_markdown_table_headers(lines: list[str]) -> list[str]:
    headers: list[str] = []
    for i in range(len(lines) - 1):
        cur = lines[i].strip()
        nxt = lines[i + 1].strip()
        if cur.startswith("|") and nxt.startswith("|") and re.search(r"\|\s*:?-{2,}", nxt):
            headers.append(cur)
    return headers


def validate_screen_spec_text(text: str, allow_tbc: bool = False) -> tuple[dict, list[str]]:
    errors: list[str] = []
    lines = text.splitlines()

    tbc_hits = TBC_RE.findall(text)
    if tbc_hits and not allow_tbc:
        errors.append(
            f"Found {len(tbc_hits)} unresolved '[TO BE CONFIRMED]' / '[CẦN XÁC NHẬN]' marker(s). "
            "Resolve before sign-off or pass --allow-tbc."
        )

    scr_ids = sorted(set(SCR_ID_RE.findall(text)))
    if not scr_ids:
        errors.append("Missing screen identifier 'SCR-xx' (expected at least SCR-01).")

    missing_states = [
        state_name for state_name, pat in UI_STATE_PATTERNS.items() if not pat.search(text)
    ]
    if missing_states:
        errors.append(
            f"Incomplete 5 UI States coverage; missing state(s): {', '.join(missing_states)}."
        )

    table_headers = _find_markdown_table_headers(lines)
    has_validation_table = any(
        MANDATORY_COL_RE.search(h) and LEN_FMT_COL_RE.search(h) and ERR_MSG_COL_RE.search(h)
        for h in table_headers
    )
    if not has_validation_table:
        errors.append(
            "Missing Field Validation Matrix table with required columns "
            "(Mandatory / Bắt buộc, Min/Max Length or Regex/Format, Inline Error Message / Thông báo lỗi)."
        )

    if not ACTION_TABLE_RE.search(text):
        errors.append("Missing Button / Event Action table ('BTN-xx' / Action ID).")
    if not DEBOUNCE_RE.search(text):
        errors.append(
            "Missing double-click / debounce / in-flight spinner lock specification in Button Action section."
        )
    if not TARGET_BINDING_RE.search(text):
        errors.append(
            "Action table does not link interactive events to any target 'UC-xx' or 'API-xx' identifier."
        )

    summary = {
        "screens": scr_ids,
        "states_covered": 5 - len(missing_states),
        "tables_found": len(table_headers),
    }
    return summary, errors


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Validate UI/UX Screen Specification (SCR-xx) Markdown documents."
    )
    parser.add_argument("files", nargs="+", help="Path(s) to Screen Spec Markdown (.md) file(s)")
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
        summary, errors = validate_screen_spec_text(
            path.read_text(encoding="utf-8"), allow_tbc=args.allow_tbc
        )
        if errors:
            exit_code = 1
            print(f"[FAIL] {path}")
            for err in errors:
                print(f"   - {err}")
        else:
            print(
                f"[PASS] {path} (screens={','.join(summary['screens'])}, "
                f"states={summary['states_covered']}/5, tables={summary['tables_found']})"
            )
    return exit_code


if __name__ == "__main__":
    sys.exit(main())
