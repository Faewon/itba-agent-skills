#!/usr/bin/env python3
"""
Deterministic Validator for BA Elicitation Plans & Interview Guides.

Checks Markdown elicitation plans (English or Vietnamese) for:
1. Elicitation Objectives section.
2. Stakeholder & Session Schedule table.
3. Pre-Interview Document Analysis & Gap Log section.
4. Role-segmented Question Bank (`Q-xx` IDs mapped to target roles/personas).
5. Closed Yes/No / Leading Question heuristic audit (fails if >40% of `Q-xx`
   questions are closed Yes/No prompts without open/probing follow-up clauses).

Exit codes:
  0 = PASS
  1 = FAIL
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

OBJ_HEADING_RE = re.compile(
    r"^#{1,3}\s+.*(?:objective|mục tiêu khảo sát|mục tiêu elicitation|mục tiêu\s*&|调研目标|需求获取目标|ヒアリング目的|要件聴取目標)",
    re.IGNORECASE | re.MULTILINE,
)
SCHEDULE_HEADING_RE = re.compile(
    r"^#{1,3}\s+.*(?:schedule|session|stakeholder|lịch phiên|kế hoạch phỏng vấn|lịch khảo sát|phiên khảo sát|访谈计划|调研日程|会议日程|ヒアリングスケジュール|セッション計画)",
    re.IGNORECASE | re.MULTILINE,
)
DOC_GAP_HEADING_RE = re.compile(
    r"^#{1,3}\s+.*(?:document analysis|pre-interview|pre-read|gap log|phân tích tài liệu|khoảng trống|tài liệu trước|文档分析|资料缺口|事前資料分析|ギャップ記録|資料分析)",
    re.IGNORECASE | re.MULTILINE,
)
TABLE_ROW_RE = re.compile(r"^\s*\|.+\|\s*$", re.MULTILINE)

# Matches Markdown table rows containing Q-01, `Q-01`, **Q-01**, etc.
Q_TABLE_ROW_RE = re.compile(
    r"^\s*\|\s*[`*]*?(Q-\d+)[`*]*?\s*\|\s*([^|]+)\|\s*([^|]*)\|\s*([^|]+)\|\s*([^|]*)\|",
    re.MULTILINE,
)
# Fallback 3/4-column table row: | Q-01 | Role | Question | ...
Q_TABLE_SHORT_RE = re.compile(
    r"^\s*\|\s*[`*]*?(Q-\d+)[`*]*?\s*\|\s*([^|]+)\|\s*([^|]+)\|",
    re.MULTILINE,
)
# Bullet list format: - **Q-01** [Role]: Question
Q_BULLET_RE = re.compile(
    r"^\s*[-*]\s*[`*]*?(Q-\d+)[`*]*?\s*(?:\[([^\]]+)\]|\(([^)]+)\))\s*[:\-–]\s*(.+)$",
    re.MULTILINE,
)

CLOSED_EN_START_RE = re.compile(
    r"^\s*(?:do you\s+(?:want|need|like|think|have)|does\s+(?:the|it|your)|did you|"
    r"is\s+(?:it|there|this|the)|are\s+(?:there|you|they)|can\s+(?:we|you|the|users)|"
    r"could\s+(?:we|you)|will\s+(?:it|the|users)|would\s+you|should\s+(?:we|the\s+system|it)|"
    r"have\s+you\s+decided)\b",
    re.IGNORECASE,
)

CLOSED_VI_RE = re.compile(
    r"(?:^\s*(?:anh/chị có|bạn có|bộ phận có|hệ thống có|chúng ta có nên|có nên thêm|có muốn|có cần)\b|"
    r"\b(?:có muốn\s+.{1,40}\s+không|có cần\s+.{1,40}\s+không|có đồng ý\s+.{1,30}\s+không|"
    r"đúng không\s*\?|phải không\s*\?))",
    re.IGNORECASE,
)

OPEN_PROBE_RE = re.compile(
    r"\b(?:how|why|what|which|when|where|who|walk\s+me\s+through|describe|explain|under\s+what)\b|"
    r"(?:như thế nào|ra sao|tại sao|vì sao|trường hợp nào|điều kiện nào|quy trình nào|"
    r"ai là người|khi nào|ở đâu|hãy mô tả|cụ thể|"
    r"如何|怎么|为什么|哪些|什么情况|什么条件|谁负责|何时|请描述|具体|"
    r"どのように|なぜ|どのような|いつ|誰が|具体的に|説明してください)",
    re.IGNORECASE,
)


def extract_questions(text: str) -> list[dict[str, str]]:
    questions: dict[str, dict[str, str]] = {}

    for match in Q_TABLE_ROW_RE.finditer(text):
        qid, role, third_col, fourth_col, fifth_col = (s.strip() for s in match.groups())
        # Detect whether column 3 is Linked Gap (short ID) and column 4 is Primary Question
        if len(third_col) <= 28 and len(fourth_col) > len(third_col):
            q_text = f"{fourth_col} {fifth_col}".strip()
        else:
            q_text = f"{third_col} {fourth_col} {fifth_col}".strip()
        questions[qid] = {"id": qid, "role": role, "text": q_text}

    for match in Q_TABLE_SHORT_RE.finditer(text):
        qid, role, col3 = (s.strip() for s in match.groups())
        if qid not in questions:
            questions[qid] = {"id": qid, "role": role, "text": col3}

    for match in Q_BULLET_RE.finditer(text):
        qid = match.group(1).strip()
        role = (match.group(2) or match.group(3) or "").strip()
        q_text = match.group(4).strip()
        if qid not in questions:
            questions[qid] = {"id": qid, "role": role, "text": q_text}

    return list(questions.values())


def is_closed_without_probe(question_text: str) -> bool:
    cleaned = question_text.strip().strip("`\"'")
    closed_start = bool(CLOSED_EN_START_RE.search(cleaned) or CLOSED_VI_RE.search(cleaned))
    if not closed_start:
        return False
    # Allow if an explicit open probing clause accompanies the prompt
    if OPEN_PROBE_RE.search(cleaned):
        return False
    return True


def validate_plan(path: Path, max_closed_ratio: float = 0.40) -> tuple[list[str], list[str], dict]:
    errors: list[str] = []
    warnings: list[str] = []

    if not path.is_file():
        return [f"File not found: {path}"], [], {}

    text = path.read_text(encoding="utf-8")

    if not OBJ_HEADING_RE.search(text):
        errors.append(
            "Missing 'Elicitation Objectives' / 'Mục tiêu khảo sát' section heading."
        )

    if not SCHEDULE_HEADING_RE.search(text):
        errors.append(
            "Missing 'Stakeholder & Session Schedule' / 'Lịch phiên khảo sát' section heading."
        )

    if not DOC_GAP_HEADING_RE.search(text):
        errors.append(
            "Missing 'Pre-Interview Document Analysis & Gap Log' / 'Phân tích tài liệu & Khoảng trống' section heading."
        )

    if len(TABLE_ROW_RE.findall(text)) < 4:
        errors.append(
            "Missing structured Markdown tables for Session Schedule / Document Gaps / Question Bank."
        )

    questions = extract_questions(text)
    if not questions:
        errors.append(
            "No traceable interview questions ('Q-01', 'Q-02', ...) mapped to target roles were found."
        )
        return errors, warnings, {"total_q": 0, "roles": 0, "closed_q": 0, "closed_ratio": 0.0}

    if len(questions) < 3:
        errors.append(
            f"Question Bank contains only {len(questions)} question(s); include at least 3 role-mapped Q-xx items."
        )

    unmapped_q = [
        q["id"]
        for q in questions
        if not q["role"] or q["role"] in {"-", "—", "TBD", "N/A"}
    ]
    if unmapped_q:
        errors.append(
            f"Questions missing target Stakeholder Role/Persona mapping: {', '.join(unmapped_q)}"
        )

    distinct_roles = {q["role"].lower() for q in questions if q["role"]}
    if len(distinct_roles) < 2:
        warnings.append(
            "All Q-xx questions map to a single role; segment across Sponsor, Ops/Compliance, and IT/Core personas."
        )

    closed_ids = [q["id"] for q in questions if is_closed_without_probe(q["text"])]
    closed_ratio = len(closed_ids) / len(questions)

    if closed_ratio > max_closed_ratio:
        errors.append(
            f"Closed Yes/No question ratio is {closed_ratio:.0%} ({len(closed_ids)}/{len(questions)}: "
            f"{', '.join(closed_ids)}), exceeding the {max_closed_ratio:.0%} ceiling. "
            "Rewrite as open/probing questions ('How...', 'Walk me through...', 'Như thế nào...')."
        )
    elif closed_ids:
        warnings.append(
            f"Detected {len(closed_ids)} closed Yes/No question(s) without open follow-up probe "
            f"({closed_ratio:.0%} <= {max_closed_ratio:.0%} ceiling): {', '.join(closed_ids)}"
        )

    stats = {
        "total_q": len(questions),
        "roles": len(distinct_roles),
        "closed_q": len(closed_ids),
        "closed_ratio": closed_ratio,
    }
    return errors, warnings, stats


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Validate a BA Elicitation Plan & Role-Tailored Interview Guide Markdown file."
    )
    parser.add_argument("path", help="Path to the Elicitation Plan Markdown (.md) file")
    parser.add_argument(
        "--max-closed-ratio",
        type=float,
        default=0.40,
        help="Maximum allowed ratio of closed Yes/No questions without open probing (default: 0.40)",
    )
    args = parser.parse_args()

    errors, warnings, stats = validate_plan(Path(args.path), max_closed_ratio=args.max_closed_ratio)

    if stats:
        print(
            f"Scanned '{args.path}' | Questions (Q-xx)={stats['total_q']} | "
            f"Distinct Roles={stats['roles']} | "
            f"Closed Yes/No={stats['closed_q']} ({stats['closed_ratio']:.1%})"
        )

    for w in warnings:
        print(f"[WARN] {w}")

    if errors:
        for e in errors:
            print(f"[FAIL] {e}")
        return 1

    print("[PASS] Elicitation Plan validation passed with 0 errors.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
