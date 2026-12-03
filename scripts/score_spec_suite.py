#!/usr/bin/env python3
"""
Deterministic ITBA Specification Suite Quality Scorecard (0-100, Zero Dependencies).

Evaluates any specification directory across 6 rubric dimensions defined in
evals/quality-rubrics.json:
  1. Structural & Validator Health (25 pts)
  2. Bi-Directional Traceability   (25 pts)
  3. TBC Hygiene                   (15 pts)
  4. Quantified Measurability      (15 pts)
  5. Exception & Edge-Case Coverage(10 pts)
  6. Diagram & Contract Alignment  (10 pts)

Usage:
  python3 scripts/score_spec_suite.py examples/ekyc-onboarding/
  python3 scripts/score_spec_suite.py examples/ekyc-onboarding/ --json
  python3 scripts/score_spec_suite.py examples/ekyc-onboarding/ --min-score 85 --md ./out/scorecard.md
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))

from audit_spec_traceability import audit_traceability, collect_md_files  # noqa: E402
from export_html_portal import check_artifact_quality  # noqa: E402
from generate_rtm import build_rtm_data  # noqa: E402

QUANTIFIER_RE = re.compile(
    r"\b(?:\d+(?:\.\d+)?\s*(?:ms|sec|s|min|hours?|days?|%|tps|rps|req/s|mb|gb|kb|users?)|"
    r"p95|p99|sla|rpo|rto|decimal\(\d+,\d+\)|http\s*[45]\d\d|tls\s*1\.[23]|aes-256)\b",
    re.IGNORECASE,
)

VAGUE_ADJECTIVE_RE = re.compile(
    r"\b(?:very\s+fast|as\s+fast\s+as\s+possible|user[- ]friendly|easy\s+to\s+use|"
    r"highly\s+scalable|completely\s+secure|nice\s+ui|good\s+performance)\b",
    re.IGNORECASE,
)

EXCEPTION_RE = re.compile(
    r"\b(?:exception|alternate\s+flow|error\s+handling|timeout|rollback|fallback|"
    r"idempoten|dead[- ]letter|dlq|circuit\s+breaker|retry|409|422|429|503)\b|"
    r"ngoại\s+lệ|luồng\s+thay\s+thế|hoàn\s+tác|quá\s+thời\s+gian|"
    r"异常|替代流程|回滚|超时|幂等|死信|"
    r"例外|代替フロー|ロールバック|タイムアウト|冪等",
    re.IGNORECASE,
)

CONTRACT_HINT_RE = re.compile(
    r"\b(?:GET|POST|PUT|PATCH|DELETE)\s+/|@startuml|schema|payload|topic|event|"
    r"endpoint|request\s+body|response\s+body|json|ddl|foreign\s+key",
    re.IGNORECASE,
)


def grade_for(score: float) -> str:
    if score >= 90:
        return "A"
    if score >= 80:
        return "B"
    if score >= 70:
        return "C"
    if score >= 60:
        return "D"
    return "F"


def score_spec_directory(spec_dir: Path) -> dict[str, Any]:
    if not spec_dir.is_dir():
        raise ValueError(f"Specification directory not found: {spec_dir}")

    all_files = sorted(
        p for p in spec_dir.rglob("*") if p.is_file() and p.suffix.lower() in (".md", ".puml", ".drawio")
    )
    if not all_files:
        raise ValueError(f"No specification files (.md, .puml, .drawio) found in {spec_dir}")

    md_files = collect_md_files([str(spec_dir)])
    diagram_files = [p for p in all_files if p.suffix.lower() in (".puml", ".drawio")]

    # 1. Structural & Validator Health (25 pts)
    validator_results = []
    matched_count = 0
    passed_count = 0
    for f in all_files:
        res = check_artifact_quality(f)
        if res["skill"]:
            matched_count += 1
            if res["status"] == "PASS":
                passed_count += 1
            validator_results.append({"file": str(f.relative_to(spec_dir)), **res})

    if matched_count > 0:
        struct_pts = round(25.0 * (passed_count / matched_count), 1)
        struct_note = f"{passed_count}/{matched_count} matched skill validators passed."
    else:
        struct_pts = 15.0 if md_files else 0.0
        struct_note = "No standard filename-matched validators; baseline Markdown structure credit applied."

    # 2. Bi-Directional Traceability (25 pts)
    rtm = build_rtm_data(spec_dir) if md_files else {"fr_total": 0, "fr_uc_pct": 0.0, "fr_tc_pct": 0.0, "tbc_count": 0}
    _, trace_errors = audit_traceability(md_files, require_tc=False) if md_files else ({}, [])
    if rtm.get("fr_total", 0) > 0:
        uc_score = 10.0 * (float(rtm["fr_uc_pct"]) / 100.0)
        tc_score = 10.0 * (float(rtm["fr_tc_pct"]) / 100.0)
        clean_bonus = 5.0 if not trace_errors else max(0.0, 5.0 - 2.0 * len(trace_errors))
        trace_pts = round(uc_score + tc_score + clean_bonus, 1)
        trace_note = (
            f"FR={rtm['fr_total']}, FR→UC/US={rtm['fr_uc_pct']}%, FR→TC={rtm['fr_tc_pct']}%, "
            f"audit errors={len(trace_errors)}."
        )
    else:
        trace_pts = 12.0 if not trace_errors and md_files else 5.0
        trace_note = "No FR-xx requirements table detected; partial traceability credit applied."

    # 3. TBC Hygiene (15 pts)
    tbc_count = int(rtm.get("tbc_count", 0))
    tbc_pts = round(max(0.0, 15.0 - 3.0 * tbc_count), 1)
    tbc_note = "0 unresolved TBC markers." if tbc_count == 0 else f"{tbc_count} unresolved TBC marker(s) found."

    # Read full prose text for Dimensions 4, 5, 6
    combined_md = "\n".join(p.read_text(encoding="utf-8") for p in md_files)
    combined_all = "\n".join(p.read_text(encoding="utf-8") for p in all_files)

    # 4. Quantified Measurability (15 pts)
    quant_hits = len(QUANTIFIER_RE.findall(combined_md))
    vague_hits = len(VAGUE_ADJECTIVE_RE.findall(combined_md))
    base_meas = min(15.0, quant_hits * 1.5)
    meas_pts = round(max(0.0, base_meas - 2.5 * vague_hits), 1)
    meas_note = f"{quant_hits} concrete numeric/SLA quantifiers; {vague_hits} vague unquantified phrase(s)."

    # 5. Exception & Edge-Case Coverage (10 pts)
    exc_hits = len(EXCEPTION_RE.findall(combined_md))
    exc_pts = round(min(10.0, exc_hits * 1.25), 1)
    exc_note = f"{exc_hits} exception/timeout/rollback/boundary signals detected."

    # 6. Diagram & Contract Alignment (10 pts)
    diag_passed = sum(1 for r in validator_results if r["file"].endswith((".puml", ".drawio")) and r["status"] == "PASS")
    contract_hits = len(CONTRACT_HINT_RE.findall(combined_all))
    diag_pts = 0.0
    if diagram_files:
        diag_pts += 6.0 if diag_passed == len(diagram_files) else round(6.0 * (diag_passed / len(diagram_files)), 1)
    elif contract_hits >= 5:
        diag_pts += 5.0
    diag_pts += min(4.0, round(contract_hits * 0.5, 1))
    diag_pts = round(min(10.0, diag_pts), 1)
    diag_note = f"{len(diagram_files)} diagram file(s) ({diag_passed} validated), {contract_hits} contract/schema signals."

    dimensions = [
        {"id": "structural_validators", "name": "Structural & Validator Health", "score": struct_pts, "max": 25, "detail": struct_note},
        {"id": "traceability", "name": "Bi-Directional Traceability", "score": trace_pts, "max": 25, "detail": trace_note},
        {"id": "tbc_hygiene", "name": "TBC Hygiene", "score": tbc_pts, "max": 15, "detail": tbc_note},
        {"id": "measurability", "name": "Quantified Measurability", "score": meas_pts, "max": 15, "detail": meas_note},
        {"id": "exception_coverage", "name": "Exception & Edge-Case Coverage", "score": exc_pts, "max": 10, "detail": exc_note},
        {"id": "diagrams_contracts", "name": "Diagram & Contract Alignment", "score": diag_pts, "max": 10, "detail": diag_note},
    ]

    total_score = round(sum(d["score"] for d in dimensions), 1)
    recommendations: list[str] = []
    for d in dimensions:
        if d["score"] < d["max"] * 0.8:
            recommendations.append(f"Improve {d['name']} ({d['score']}/{d['max']}): {d['detail']}")

    return {
        "spec_dir": str(spec_dir),
        "files_scanned": len(all_files),
        "total_score": total_score,
        "max_score": 100,
        "grade": grade_for(total_score),
        "dimensions": dimensions,
        "validators": validator_results,
        "recommendations": recommendations,
    }


def render_markdown(report: dict[str, Any]) -> str:
    lines = [
        f"# ITBA Spec Quality Scorecard — `{Path(report['spec_dir']).name}`",
        "",
        f"- **Score:** **{report['total_score']} / {report['max_score']}** (Grade **{report['grade']}**)",
        f"- **Files Scanned:** {report['files_scanned']}",
        "",
        "## Dimension Breakdown",
        "",
        "| Dimension | Score | Max | Notes |",
        "|---|---:|---:|---|",
    ]
    for d in report["dimensions"]:
        lines.append(f"| {d['name']} | {d['score']} | {d['max']} | {d['detail']} |")
    if report["recommendations"]:
        lines.extend(["", "## Recommendations", ""])
        for rec in report["recommendations"]:
            lines.append(f"- {rec}")
    else:
        lines.extend(["", "## Recommendations", "", "- All dimensions meet or exceed 80% target quality."])
    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description="Compute deterministic 0-100 ITBA Spec Quality Scorecard.")
    parser.add_argument("spec_dir", help="Specification directory to score")
    parser.add_argument("--json", action="store_true", dest="as_json", help="Print full JSON report to stdout")
    parser.add_argument("--md", default="", help="Optional path to write Markdown scorecard report")
    parser.add_argument("--min-score", type=float, default=0.0, help="Fail with exit code 1 if score is below threshold")
    args = parser.parse_args()

    try:
        report = score_spec_directory(Path(args.spec_dir))
    except ValueError as exc:
        print(f"[FAIL] {exc}", file=sys.stderr)
        return 1

    if args.md:
        md_path = Path(args.md)
        md_path.parent.mkdir(parents=True, exist_ok=True)
        md_path.write_text(render_markdown(report), encoding="utf-8")

    if args.as_json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print(
            f"[SCORE] {Path(report['spec_dir']).name}: {report['total_score']}/100 "
            f"(Grade {report['grade']}) | {report['files_scanned']} files"
        )
        for d in report["dimensions"]:
            print(f"  - {d['name']:<32} {d['score']:>4}/{d['max']:<2}  ({d['detail']})")

    if args.min_score > 0 and report["total_score"] < args.min_score:
        print(
            f"[FAIL] Score {report['total_score']} is below required --min-score {args.min_score}",
            file=sys.stderr,
        )
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
