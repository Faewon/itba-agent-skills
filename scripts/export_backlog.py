#!/usr/bin/env python3
"""
Offline Jira & Azure DevOps (ADO) Backlog CSV Exporter (Zero External Dependencies).

Parses ITBA Markdown specifications (User Stories US-xx, Use Cases UC-xx,
Functional Requirements FR-xx, and UAT Test Cases TC-xx) across EN/VI/ZH/JA
and exports RFC-4180 CSV files ready for direct import into Jira or Azure DevOps.

Usage:
  python3 scripts/export_backlog.py examples/ekyc-onboarding/ --format jira -o ./out/jira-backlog.csv
  python3 scripts/export_backlog.py examples/ekyc-onboarding/ --format ado -o ./out/ado-backlog.csv
"""

from __future__ import annotations

import argparse
import csv
import re
import sys
from pathlib import Path

ID_RE = re.compile(r"\b(?:OBJ|BR|FR|NFR|SYS|UC|US|API|TC|CR|DE|AI|PII|ORR)-\d+\b")
HEADING_ITEM_RE = re.compile(r"^#{2,4}\s+`?(?P<id>(?:US|UC|TC|FR)-\d+)`?\s*[:：\-—]?\s*(?P<title>.+)$")
TABLE_ROW_RE = re.compile(r"^\|(.+)\|$")
PRIORITY_MAP = {
    "must": "High",
    "high": "High",
    "p0": "Highest",
    "p1": "High",
    "should": "Medium",
    "medium": "Medium",
    "p2": "Medium",
    "could": "Low",
    "low": "Low",
    "p3": "Low",
    "won't": "Lowest",
    "wont": "Lowest",
}


def collect_md_files(paths: list[str]) -> list[Path]:
    files: list[Path] = []
    for raw in paths:
        p = Path(raw)
        if p.is_dir():
            files.extend(sorted(p.rglob("*.md")))
        elif p.is_file() and p.suffix.lower() == ".md":
            files.append(p)
    return files


def infer_priority(text: str) -> str:
    low = text.lower()
    for key, val in PRIORITY_MAP.items():
        if re.search(rf"\b{re.escape(key)}\b", low):
            return val
    return "Medium"


def issue_type_for(item_id: str, fmt: str) -> str:
    prefix = item_id.split("-", 1)[0]
    if fmt == "ado":
        if prefix == "TC":
            return "Test Case"
        if prefix == "FR":
            return "Feature"
        return "User Story"
    if prefix == "TC":
        return "Test"
    if prefix == "FR":
        return "Task"
    return "Story"


def parse_markdown_items(md_path: Path) -> list[dict[str, str]]:
    lines = md_path.read_text(encoding="utf-8").splitlines()
    items: list[dict[str, str]] = []
    seen_ids: set[str] = set()

    # 1. Parse heading-based US-xx / UC-xx / TC-xx blocks
    idx = 0
    while idx < len(lines):
        m = HEADING_ITEM_RE.match(lines[idx].strip())
        if m:
            item_id = m.group("id")
            title = m.group("title").strip().strip("`")
            block_lines: list[str] = []
            idx += 1
            while idx < len(lines) and not lines[idx].strip().startswith("#"):
                block_lines.append(lines[idx])
                idx += 1
            block_text = "\n".join(block_lines).strip()
            ac_lines = [
                ln.strip()
                for ln in block_lines
                if re.search(
                    r"\b(given|when|then|expected|acceptance|verify)\b|khi|thì|kết quả|预期|验收|前提|期待結果",
                    ln,
                    re.IGNORECASE,
                )
            ]
            trace_ids = sorted(set(ID_RE.findall(block_text)) - {item_id})
            items.append(
                {
                    "id": item_id,
                    "summary": f"[{item_id}] {title}",
                    "description": block_text[:1500] if block_text else title,
                    "priority": infer_priority(block_text),
                    "labels": f"itba,{md_path.stem},{item_id.split('-')[0].lower()}",
                    "acceptance_criteria": " | ".join(ac_lines[:6]) if ac_lines else "See specification section.",
                    "traceability": ", ".join(trace_ids),
                }
            )
            seen_ids.add(item_id)
        else:
            idx += 1

    # 2. Parse table rows containing US-xx / TC-xx / FR-xx not already captured
    for line in lines:
        m = TABLE_ROW_RE.match(line.strip())
        if not m:
            continue
        cells = [c.strip().strip("`") for c in m.group(1).split("|")]
        if not cells or all(set(c) <= {"-", ":", " "} for c in cells):
            continue
        first_match = re.search(r"\b((?:US|TC|FR)-\d+)\b", cells[0])
        if not first_match:
            continue
        item_id = first_match.group(1)
        if item_id in seen_ids:
            continue
        row_joined = " | ".join(cells)
        title_cell = next((c for c in cells[1:] if c and not ID_RE.fullmatch(c) and len(c) > 4), item_id)
        trace_ids = sorted(set(ID_RE.findall(row_joined)) - {item_id})
        items.append(
            {
                "id": item_id,
                "summary": f"[{item_id}] {title_cell[:140]}",
                "description": row_joined,
                "priority": infer_priority(row_joined),
                "labels": f"itba,{md_path.stem},{item_id.split('-')[0].lower()}",
                "acceptance_criteria": cells[-1] if len(cells) >= 3 else row_joined,
                "traceability": ", ".join(trace_ids),
            }
        )
        seen_ids.add(item_id)

    return items


def export_backlog_csv(paths: list[str], fmt: str, out_path: Path) -> int:
    md_files = collect_md_files(paths)
    if not md_files:
        raise ValueError("No Markdown files found in provided input paths.")

    all_items: list[dict[str, str]] = []
    seen_global: set[str] = set()
    for f in md_files:
        for item in parse_markdown_items(f):
            if item["id"] not in seen_global:
                seen_global.add(item["id"])
                all_items.append(item)

    if not all_items:
        raise ValueError("No US-xx, UC-xx, FR-xx, or TC-xx backlog items found in input Markdown files.")

    out_path.parent.mkdir(parents=True, exist_ok=True)
    if fmt == "ado":
        headers = [
            "Work Item Type",
            "Title",
            "Description",
            "Priority",
            "Tags",
            "Acceptance Criteria",
            "Traceability IDs",
        ]
    else:
        headers = [
            "Issue Type",
            "Summary",
            "Description",
            "Priority",
            "Labels",
            "Acceptance Criteria",
            "Traceability IDs",
        ]

    with out_path.open("w", encoding="utf-8", newline="") as fh:
        writer = csv.writer(fh, quoting=csv.QUOTE_MINIMAL)
        writer.writerow(headers)
        for item in all_items:
            writer.writerow(
                [
                    issue_type_for(item["id"], fmt),
                    item["summary"],
                    item["description"],
                    item["priority"],
                    item["labels"].replace(",", "; ") if fmt == "ado" else item["labels"],
                    item["acceptance_criteria"],
                    item["traceability"],
                ]
            )
    return len(all_items)


def main() -> int:
    parser = argparse.ArgumentParser(description="Export ITBA Markdown specs to Jira or Azure DevOps CSV.")
    parser.add_argument("paths", nargs="+", help="Markdown files or specification directories")
    parser.add_argument("--format", choices=("jira", "ado"), default="jira", help="Target CSV format (jira or ado)")
    parser.add_argument("-o", "--output", required=True, help="Output CSV path")
    args = parser.parse_args()

    try:
        count = export_backlog_csv(args.paths, args.format, Path(args.output))
    except ValueError as exc:
        print(f"[FAIL] {exc}", file=sys.stderr)
        return 1

    print(f"[PASS] Exported {count} backlog work items ({args.format.upper()}) -> {args.output}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
