#!/usr/bin/env python3
"""
ITBA Master Blueprint Generator (Offline Reasoning Engine).

Combines BM25 matches across domains.csv, nfr-benchmarks.csv, ba-anti-patterns.csv,
and review-checklist.csv to emit a crisp ASCII ITBA Blueprint or persist ba-spec/MASTER.md.

Usage:
  python3 scripts/ba_blueprint.py "online eKYC banking onboarding"
  python3 scripts/ba_blueprint.py "dat lich phong kham" --project "Medi Clinic" --persist ./ba-spec
"""

from __future__ import annotations

import argparse
import sys
import textwrap
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPT_DIR))

from search import bm25_search, load_rows  # noqa: E402


def wrap_box_lines(label: str, text: str, width: int = 86) -> list[str]:
    indent = "     "
    body_w = width - len(indent) - 2
    out = [f"  {label}:"]
    for raw_line in text.splitlines():
        for chunk in textwrap.wrap(raw_line, width=body_w) or [""]:
            out.append(f"{indent}{chunk}")
    return out


def recommend_skill_pipeline(domain_id: str, category: str) -> list[str]:
    if domain_id == "DOM-09":
        return [
            "ba-stakeholder-scope",
            "ba-gap-ooa",
            "ba-erd-data-model",
            "ba-data-migration-cutover",
            "ba-sql-analytics-report",
            "ba-uat-test-suite",
            "ba-spec-reviewer",
        ]
    if category in ("Finance", "Insurance"):
        return [
            "ba-stakeholder-scope",
            "ba-elicitation-plan",
            "ba-brd-writer",
            "ba-bpmn-architect",
            "ba-srs-writer",
            "ba-rbac-audit-spec",
            "ba-erd-data-model",
            "ba-api-integration-spec",
            "ba-spec-reviewer",
            "ba-uat-test-suite",
        ]
    return [
        "ba-stakeholder-scope",
        "ba-elicitation-plan",
        "ba-gap-ooa",
        "ba-brd-writer",
        "ba-usecase-spec",
        "ba-screen-ui-spec",
        "ba-erd-data-model",
        "ba-user-story",
        "ba-spec-reviewer",
        "ba-uat-test-suite",
    ]


def build_blueprint(query: str, project_name: str | None = None) -> tuple[str, str]:
    domain_hits = bm25_search(query, domain="domains", top_k=1)
    if domain_hits:
        dom = domain_hits[0]["data"]
    else:
        # Fallback to first general enterprise SaaS row if query is ultra-generic
        dom = load_rows("domains")[0][1]

    nfr_query = f"{query} {dom['keywords']} {dom['mandatory_controls']}"
    nfr_hits = bm25_search(nfr_query, domain="nfr", top_k=4)
    ap_hits = bm25_search(f"{query} {dom['domain_anti_patterns']} brd stakeholder state", domain="anti-patterns", top_k=4)
    rev_hits = bm25_search(f"{query} critical security traceability state", domain="review", top_k=5)

    title = (project_name or dom["domain"]).upper()
    W = 88
    border = "+" + "-" * (W - 2) + "+"

    def pad(line: str) -> str:
        if len(line) > W - 4:
            line = line[: W - 7] + "..."
        return "| " + line.ljust(W - 4) + " |"

    ascii_lines: list[str] = [
        border,
        pad(f"ITBA MASTER BLUEPRINT: {title}"),
        pad(f"DOMAIN: {dom['domain']} ({dom['category']})  |  ID: {dom['id']}"),
        border,
        pad(""),
    ]

    for block_label, block_val in [
        ("CHANNEL SPLIT", dom["channel_split"]),
        ("KEY STAKEHOLDERS", dom["key_stakeholders"]),
        ("CORE OOA OBJECTS", dom["core_objects"]),
        ("MANDATORY CONTROLS", dom["mandatory_controls"]),
    ]:
        for ln in wrap_box_lines(block_label, block_val, width=W - 2):
            ascii_lines.append(pad(ln))
        ascii_lines.append(pad(""))

    ascii_lines.append(pad("  QUANTIFIED NFR TARGETS:"))
    for hit in nfr_hits:
        r = hit["data"]
        wrapped = textwrap.wrap(f"[{r['id']} {r['category']}] {r['quantified_target']}", width=W - 11)
        for i, ln in enumerate(wrapped):
            prefix = "     - " if i == 0 else "       "
            ascii_lines.append(pad(f"{prefix}{ln}"))
    ascii_lines.append(pad(""))

    ascii_lines.append(pad("  ANTI-PATTERNS TO AVOID:"))
    for i, ln in enumerate(textwrap.wrap(f"[DOMAIN] {dom['domain_anti_patterns']}", width=W - 11)):
        prefix = "     x " if i == 0 else "       "
        ascii_lines.append(pad(f"{prefix}{ln}"))
    for hit in ap_hits[:3]:
        r = hit["data"]
        for i, ln in enumerate(textwrap.wrap(f"[{r['id']}] {r['anti_pattern']}", width=W - 11)):
            prefix = "     x " if i == 0 else "       "
            ascii_lines.append(pad(f"{prefix}{ln}"))
    ascii_lines.append(pad(""))

    pipeline = recommend_skill_pipeline(dom["id"], dom["category"])
    pipeline_str = " -> ".join(pipeline)

    ascii_lines.append(pad("  RECOMMENDED SKILL PIPELINE:"))
    for ln in textwrap.wrap(pipeline_str, width=W - 11):
        ascii_lines.append(pad(f"     {ln}"))
    ascii_lines.append(pad(""))

    ascii_lines.append(pad("  PRE-DELIVERY QUALITY GATES:"))
    for hit in rev_hits[:5]:
        r = hit["data"]
        for i, ln in enumerate(textwrap.wrap(f"({r['severity']}) {r['check_rule']}", width=W - 14)):
            prefix = "     [ ] " if i == 0 else "         "
            ascii_lines.append(pad(f"{prefix}{ln}"))
    ascii_lines.append(pad(""))
    ascii_lines.append(border)

    ascii_box = "\n".join(ascii_lines)

    md_lines = [
        f"# ITBA Master Blueprint — {project_name or dom['domain']}",
        "",
        f"- **Matched Domain:** `{dom['id']}` — {dom['domain']} ({dom['category']})",
        f"- **Query:** `{query}`",
        "",
        "## 1. Channel Split & Scope Boundary",
        dom["channel_split"],
        "",
        "## 2. Recommended Key Stakeholders",
        dom["key_stakeholders"],
        "",
        "## 3. Core OOA Domain Objects",
        dom["core_objects"],
        "",
        "## 4. Mandatory Compliance & Security Controls",
        dom["mandatory_controls"],
        "",
        "## 5. Quantified NFR Benchmarks",
    ]
    for hit in nfr_hits:
        r = hit["data"]
        md_lines.append(f"- **`{r['id']}` ({r['category']}):** {r['quantified_target']} *(Verify: {r['verification_method']})*")
    md_lines.append("")
    md_lines.append("## 6. Anti-Patterns to Avoid")
    md_lines.append(f"- **Domain Rule:** {dom['domain_anti_patterns']}")
    for hit in ap_hits[:3]:
        r = hit["data"]
        md_lines.append(f"- **`{r['id']}` ({r['stage']}):** {r['anti_pattern']} → *{r['correct_practice']}*")
    md_lines.append("")
    md_lines.append("## 7. Recommended ITBA Skill Pipeline")
    md_lines.append("`" + "` -> `".join(pipeline) + "`")
    md_lines.append("")
    md_lines.append("## 8. Pre-Delivery Review Checklist")
    for hit in rev_hits[:5]:
        r = hit["data"]
        md_lines.append(f"- [ ] **[{r['severity']}] `{r['id']}`:** {r['check_rule']}")

    return ascii_box, "\n".join(md_lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate an ITBA Master Blueprint from query.")
    parser.add_argument("query", help="Project description or keywords (EN or VI)")
    parser.add_argument("--project", default=None, help="Optional project name for the header")
    parser.add_argument(
        "--persist",
        default=None,
        help="Optional directory to write MASTER.md (e.g., ./ba-spec)",
    )
    args = parser.parse_args()

    ascii_box, md_doc = build_blueprint(args.query, project_name=args.project)
    print(ascii_box)

    if args.persist:
        out_dir = Path(args.persist)
        out_dir.mkdir(parents=True, exist_ok=True)
        out_file = out_dir / "MASTER.md"
        out_file.write_text(md_doc, encoding="utf-8")
        print(f"\nPersisted Master Blueprint -> {out_file}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
