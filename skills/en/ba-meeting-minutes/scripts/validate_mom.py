#!/usr/bin/env python3
"""
Deterministic Validator for ITBA Elicitation Meeting Minutes (MoM) Markdown Artifacts.

Checks:
1. Presence of Confirmed Decisions section and at least one DEC-xx ID.
2. Presence of an Action Items Markdown table where every row has a non-empty
   Owner and a concrete Deadline (or explicit [TO BE CONFIRMED] / [CẦN XÁC NHẬN]),
   rejecting vague deadlines such as ASAP, soon, or sớm.
3. Presence of Open Questions section and at least one OQ-xx ID.
4. Presence of a Client Confirmation Email draft section.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

SEP_CELL_RE = re.compile(r"^:?-+:?$")
DEC_ID_RE = re.compile(r"\bDEC-\d+\b")
OQ_ID_RE = re.compile(r"\bOQ-\d+\b")
TBC_RE = re.compile(r"(\[TO BE CONFIRMED\]|\[CẦN XÁC NHẬN\]|\[待确认\]|\[要確認\])", re.IGNORECASE)

DATE_RE = re.compile(
    r"(\b\d{4}-\d{2}-\d{2}\b|"
    r"\b\d{1,2}[/-]\d{1,2}(?:[/-]\d{2,4})?\b|"
    r"\b(?:jan|feb|mar|apr|may|jun|jul|aug|sep|sept|oct|nov|dec)[a-z]*\s+\d{1,2}\b|"
    r"\b\d{1,2}\s+(?:jan|feb|mar|apr|may|jun|jul|aug|sep|sept|oct|nov|dec)[a-z]*\b|"
    r"\d{4}年\d{1,2}月\d{1,2}日|\d{1,2}月\d{1,2}日)",
    re.IGNORECASE,
)

VAGUE_DEADLINE_RE = re.compile(
    r"(\b(?:asap|soon|later|urgent|tbd|tba|next\s+week|whenever)\b|"
    r"càng\s+sớm\s+càng\s+tốt|\bsớm\b|\bgấp\b|tuần\s+sau|khi\s+nào\s+xong|尽快|下周|待定|なるべく早く|来週|未定)",
    re.IGNORECASE,
)

UNNAMED_TEAM_ONLY_RE = re.compile(
    r"^(?:the\s+)?(?:(?:it|ops|dev|qa|ba|tech|legal|security|business)\s+team|"
    r"team\s+(?:it|ops|dev|qa|ba|tech|vận\s+hành|kỹ\s+thuật)|"
    r"bộ\s+phận\s+(?:it|vận\s+hành|pháp\s+chế|kỹ\s+thuật)|"
    r"phòng\s+(?:it|vận\s+hành|kỹ\s+thuật)|(?:研发|技术|运维|业务|法务|测试)团队|(?:開発|運用|業務|法務|QA)チーム)(?:\s+to\s+\w+)?$",
    re.IGNORECASE,
)

DEC_SECTION_RE = re.compile(r"(confirmed\s+decisions|\bdecisions\b|quyết\s+định\s+đã\s+chốt|已确认决策|决策事项|決定事項|合意事項)", re.IGNORECASE)
OQ_SECTION_RE = re.compile(r"(open\s+questions|câu\s+hỏi\s+mở|điểm\s+cần\s+xác\s+nhận|待确认问题|未决问题|オープン課題|未決事項|確認事項)", re.IGNORECASE)
EMAIL_SECTION_RE = re.compile(
    r"(confirmation\s+email|email\s+xác\s+nhận|\bsubject\s*:|\btiêu\s+đề\s*:|确认邮件|邮件草稿|主题\s*[:：]|確認メール|件名\s*[:：])",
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


def find_action_items_table(
    tables: list[tuple[list[str], list[list[str]]]],
) -> tuple[list[str], list[list[str]], int, int] | None:
    for headers, rows in tables:
        owner_idx = None
        due_idx = None
        has_task = False
        for idx, h in enumerate(headers):
            hl = h.lower()
            if any(k in hl for k in ("action item", "nội dung công việc", "đầu việc", "công việc", "task", "行动项", "待办", "任务", "アクション", "タスク")):
                has_task = True
            if owner_idx is None and any(k in hl for k in ("owner", "người phụ trách", "phụ trách", "pic", "负责人", "担当者")):
                owner_idx = idx
            if due_idx is None and any(k in hl for k in ("due date", "deadline", "thời hạn", "hạn hoàn thành", "hạn", "截止日期", "期限", "期日")):
                due_idx = idx
        if has_task and owner_idx is not None and due_idx is not None:
            return headers, rows, owner_idx, due_idx
    return None


def validate_mom_doc(text: str) -> list[str]:
    errors: list[str] = []

    if not DEC_SECTION_RE.search(text):
        errors.append("Missing Confirmed Decisions ('Confirmed Decisions' / 'Các quyết định đã chốt') section.")
    if not DEC_ID_RE.search(text):
        errors.append("Missing traceable decision IDs matching 'DEC-xx' (e.g., DEC-01).")

    tables = parse_markdown_tables(text)
    action_tbl = find_action_items_table(tables)
    if action_tbl is None:
        errors.append(
            "Missing Action Items Markdown table with Action Item, Owner ('Người phụ trách'), and Due Date ('Thời hạn') columns."
        )
    else:
        _, rows, owner_idx, due_idx = action_tbl
        if not rows:
            errors.append("Action Items table contains 0 rows.")
        for r_idx, row in enumerate(rows, start=1):
            owner = row[owner_idx].strip().strip("`* ") if owner_idx < len(row) else ""
            due = row[due_idx].strip().strip("`* ") if due_idx < len(row) else ""

            if not owner or owner in ("-", "—", "N/A", "n/a"):
                errors.append(
                    f"Action Item row {r_idx} has an empty Owner; specify a named owner or '[TO BE CONFIRMED]' / '[CẦN XÁC NHẬN]'."
                )
            elif owner.upper() in ("TBD", "TBA") and not TBC_RE.search(owner):
                errors.append(
                    f"Action Item row {r_idx} uses '{owner}' for Owner; use explicit '[TO BE CONFIRMED]' / '[CẦN XÁC NHẬN]'."
                )
            elif UNNAMED_TEAM_ONLY_RE.match(owner) and not TBC_RE.search(owner):
                errors.append(
                    f"Action Item row {r_idx} assigns generic group '{owner}' without a specific person or '[TO BE CONFIRMED]' / '[CẦN XÁC NHẬN]'."
                )

            if not due or due in ("-", "—", "N/A", "n/a"):
                errors.append(
                    f"Action Item row {r_idx} has an empty Due Date / Deadline; provide a concrete date or '[TO BE CONFIRMED]' / '[CẦN XÁC NHẬN]'."
                )
            else:
                has_date = bool(DATE_RE.search(due))
                has_tbc = bool(TBC_RE.search(due))
                vague = VAGUE_DEADLINE_RE.search(due)
                if vague and not (has_date or has_tbc):
                    errors.append(
                        f"Action Item row {r_idx} has vague deadline '{due}' ('{vague.group(0)}'); use a concrete date or '[TO BE CONFIRMED]' / '[CẦN XÁC NHẬN]'."
                    )
                elif not (has_date or has_tbc):
                    errors.append(
                        f"Action Item row {r_idx} deadline '{due}' lacks a recognizable date (e.g., YYYY-MM-DD, DD/MM, Nov 20) or '[TO BE CONFIRMED]' / '[CẦN XÁC NHẬN]'."
                    )

    if not OQ_SECTION_RE.search(text):
        errors.append("Missing Open Questions ('Open Questions' / 'Câu hỏi mở') section.")
    if not OQ_ID_RE.search(text):
        errors.append("Missing traceable Open Question IDs matching 'OQ-xx' (e.g., OQ-01).")

    if not EMAIL_SECTION_RE.search(text):
        errors.append("Missing Client Confirmation Email ('Confirmation Email' / 'Email xác nhận') draft section.")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Validate ITBA Meeting Minutes (MoM): DEC-xx decisions, Action Items (Owner + concrete Deadline), OQ-xx open questions, and Confirmation Email."
    )
    parser.add_argument(
        "files",
        nargs="+",
        help="One or more Markdown (.md) Meeting Minutes files to validate.",
    )
    args = parser.parse_args()

    total_errors = 0
    for raw_path in args.files:
        path = Path(raw_path)
        if not path.exists():
            print(f"[FAIL] File not found: {path}")
            total_errors += 1
            continue
        errs = validate_mom_doc(path.read_text(encoding="utf-8"))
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
