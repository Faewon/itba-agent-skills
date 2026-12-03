#!/usr/bin/env python3
"""
Offline Backlog Exporter: Jira, Azure DevOps, Linear, GitHub Issues & Markdown Checklist.
Zero external dependencies (pure Python 3 stdlib).

Parses ITBA Markdown specifications (User Stories US-xx, Use Cases UC-xx,
Functional Requirements FR-xx, and UAT Test Cases TC-xx) across EN/VI/ZH/JA
and exports ready-to-import files for:
  - jira       (RFC-4180 CSV for Jira CSV Importer)
  - ado        (RFC-4180 CSV for Azure DevOps Boards)
  - linear     (RFC-4180 CSV for Linear CSV Importer)
  - github     (JSON array ready for GitHub Issues / gh CLI batch creation)
  - checklist  (Markdown checklist grouped by type/priority)

Usage:
  python3 scripts/export_backlog.py examples/ekyc-onboarding/ --format jira -o ./out/jira-backlog.csv
  python3 scripts/export_backlog.py examples/ekyc-onboarding/ --format ado -o ./out/ado-backlog.csv
  python3 scripts/export_backlog.py examples/ekyc-onboarding/ --format linear -o ./out/linear-backlog.csv
  python3 scripts/export_backlog.py examples/ekyc-onboarding/ --format github -o ./out/github-issues.json
  python3 scripts/export_backlog.py examples/ekyc-onboarding/ --format checklist -o ./out/backlog.md
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from pathlib import Path

ID_RE = re.compile(r"\b(?:OBJ|BR|FR|NFR|SYS|UC|US|API|TC|CR|DE|AI|PII|ORR|EVT|TRN|SLIM|ELIM)-\d+\b")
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
LINEAR_PRIORITY_MAP = {
    "Highest": "Urgent",
    "High": "High",
    "Medium": "Medium",
    "Low": "Low",
    "Lowest": "No priority",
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
    if fmt == "linear":
        if prefix == "TC":
            return "QA"
        if prefix == "FR":
            return "Feature"
        return "Story"
    if prefix == "TC":
        return "Test"
    if prefix == "FR":
        return "Task"
    return "Story"


def parse_markdown_items(md_path: Path) -> list[dict[str, str]]:
    lines = md_path.read_text(encoding="utf-8").splitlines()
    items: list[dict[str, str]] = []
    seen_ids: set[str] = set()

    # 1. Parse heading-based US-xx / UC-xx / TC-xx / FR-xx blocks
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
                    "source_file": md_path.name,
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
                "source_file": md_path.name,
            }
        )
        seen_ids.add(item_id)

    return items


def collect_backlog_items(paths: list[str]) -> list[dict[str, str]]:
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
    return all_items


def export_backlog_csv(paths: list[str], fmt: str, out_path: Path) -> int:
    all_items = collect_backlog_items(paths)
    out_path.parent.mkdir(parents=True, exist_ok=True)

    if fmt == "github":
        issues = []
        for item in all_items:
            labels = [lbl.strip() for lbl in item["labels"].split(",") if lbl.strip()]
            labels.append(f"priority:{item['priority'].lower()}")
            body_parts = [
                f"**Source:** `{item['source_file']}`",
                f"**Type:** {issue_type_for(item['id'], 'jira')} | **Priority:** {item['priority']}",
            ]
            if item["traceability"]:
                body_parts.append(f"**Traceability:** {item['traceability']}")
            body_parts.append("")
            body_parts.append("### Specification")
            body_parts.append(item["description"])
            body_parts.append("")
            body_parts.append("### Acceptance Criteria")
            body_parts.append(item["acceptance_criteria"])
            issues.append(
                {
                    "id": item["id"],
                    "title": item["summary"],
                    "body": "\n".join(body_parts),
                    "labels": labels,
                    "priority": item["priority"],
                    "traceability": [t.strip() for t in item["traceability"].split(",") if t.strip()],
                }
            )
        out_path.write_text(json.dumps(issues, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        return len(issues)

    if fmt == "checklist":
        lines = [
            "# ITBA Delivery Backlog Checklist",
            "",
            f"- **Total Work Items:** {len(all_items)}",
            "",
        ]
        for item in all_items:
            trace = f" | Traces: `{item['traceability']}`" if item["traceability"] else ""
            lines.append(
                f"- [ ] **{item['summary']}** _(Priority: {item['priority']} | Source: `{item['source_file']}`{trace})_"
            )
        out_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
        return len(all_items)

    if fmt == "linear":
        headers = [
            "Title",
            "Description",
            "Priority",
            "Status",
            "Labels",
            "Estimate",
            "Identifier",
        ]
        with out_path.open("w", encoding="utf-8", newline="") as fh:
            writer = csv.writer(fh, quoting=csv.QUOTE_MINIMAL)
            writer.writerow(headers)
            for item in all_items:
                desc = item["description"]
                if item["acceptance_criteria"]:
                    desc += f"\n\nAcceptance Criteria:\n{item['acceptance_criteria']}"
                if item["traceability"]:
                    desc += f"\n\nTraceability: {item['traceability']}"
                linear_labels = f"{item['labels']},{issue_type_for(item['id'], 'linear').lower()}"
                writer.writerow(
                    [
                        item["summary"],
                        desc,
                        LINEAR_PRIORITY_MAP.get(item["priority"], "Medium"),
                        "Backlog",
                        linear_labels,
                        "",
                        item["id"],
                    ]
                )
        return len(all_items)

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
    parser = argparse.ArgumentParser(
        description="Export ITBA Markdown specs to Jira, Azure DevOps, Linear, GitHub Issues, or Checklist."
    )
    parser.add_argument("paths", nargs="+", help="Markdown files or specification directories")
    parser.add_argument(
        "--format",
        choices=("jira", "ado", "linear", "github", "checklist"),
        default="jira",
        help="Target format: jira | ado | linear | github | checklist",
    )
    parser.add_argument("-o", "--output", required=True, help="Output file path (.csv, .json, or .md)")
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
