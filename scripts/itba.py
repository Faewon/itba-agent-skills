#!/usr/bin/env python3
"""
Unified Offline CLI for ITBA Agent Skills (Zero External Dependencies).

Single entrypoint wrapping the entire ITBA toolkit:
  itba search ...        -> scripts/search.py
  itba blueprint ...     -> scripts/ba_blueprint.py
  itba audit ...         -> scripts/audit_spec_traceability.py
  itba rtm ...           -> scripts/generate_rtm.py
  itba portal ...        -> scripts/export_html_portal.py
  itba backlog ...       -> scripts/export_backlog.py
  itba wiki ...          -> scripts/export_wiki.py
  itba office ...        -> scripts/export_office.py
  itba score ...         -> scripts/score_spec_suite.py
  itba validate-skills   -> scripts/validate_skills.py
  itba validate-data     -> scripts/validate_data.py
  itba validate-triggers -> scripts/validate_triggers.py
  itba docs-site ...     -> scripts/build_docs_site.py
  itba mcp ...           -> mcp/itba_mcp_server.py
  itba doctor            -> Run full health check (skills, data, triggers, docs, MCP)

Usage:
  python3 scripts/itba.py --help
  python3 scripts/itba.py doctor
  python3 scripts/itba.py search "eKYC idempotency" --top 5
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

COMMANDS: dict[str, tuple[Path, str]] = {
    "search": (ROOT / "scripts" / "search.py", "Search 9-table offline ITBA & BABOK v3 knowledge base (BM25)"),
    "blueprint": (ROOT / "scripts" / "ba_blueprint.py", "Generate domain-grounded & perspective-aware ITBA Master Blueprint"),
    "audit": (ROOT / "scripts" / "audit_spec_traceability.py", "Audit cross-artifact ID traceability (OBJ/BR/FR/UC/API/TC)"),
    "rtm": (ROOT / "scripts" / "generate_rtm.py", "Generate Bi-Directional RTM (Markdown, CSV, zero-CDN HTML)"),
    "portal": (ROOT / "scripts" / "export_html_portal.py", "Compile spec directory into offline single-file HTML Spec Portal"),
    "backlog": (ROOT / "scripts" / "export_backlog.py", "Export specs to Jira, Azure DevOps, Linear, GitHub Issues, or Checklist"),
    "wiki": (ROOT / "scripts" / "export_wiki.py", "Export specs to Confluence Storage XHTML or Notion Markdown"),
    "office": (ROOT / "scripts" / "export_office.py", "Export Markdown specs to native Word (.docx) or Excel (.xlsx)"),
    "score": (ROOT / "scripts" / "score_spec_suite.py", "Compute 0-100 deterministic Spec Quality Scorecard (6 dimensions)"),
    "validate-skills": (ROOT / "scripts" / "validate_skills.py", "Validate all 124 skill packages and 4-language 5-component parity"),
    "sync-skills": (ROOT / "scripts" / "sync_skills.py", "Sync 4-language metadata & validator scripts from single canonical source"),
    "validate-data": (ROOT / "scripts" / "validate_data.py", "Validate all 9 CSV knowledge datasets"),
    "validate-triggers": (ROOT / "scripts" / "validate_triggers.py", "Run multilingual skill routing trigger evaluation suite"),
    "docs-site": (ROOT / "scripts" / "build_docs_site.py", "Build or verify static GitHub Pages catalog (docs/index.html)"),
    "mcp": (ROOT / "mcp" / "itba_mcp_server.py", "Run zero-dependency local MCP stdio server (or --self-test)"),
}


def repo_version() -> str:
    manifest = ROOT / "skill.json"
    if manifest.exists():
        try:
            data = json.loads(manifest.read_text(encoding="utf-8"))
            if isinstance(data, dict) and data.get("version"):
                return str(data["version"])
        except (OSError, json.JSONDecodeError):
            pass
    return "1.1.0"


def print_help() -> None:
    print(f"ITBA Agent Skills CLI v{repo_version()} (Zero External Dependencies)")
    print("\nUsage:")
    print("  itba <command> [options]")
    print("  python3 scripts/itba.py <command> [options]")
    print("\nCommands:")
    for name, (_, desc) in COMMANDS.items():
        print(f"  {name:<20} {desc}")
    print(f"  {'doctor':<20} Run full local verification (skills, data, triggers, docs, MCP)")
    print(f"  {'version':<20} Print installed suite version")
    print("\nExamples:")
    print('  itba search "maker checker payment" --top 5')
    print('  itba blueprint "digital banking eKYC" -p "eKYC Core" --perspective agile')
    print("  itba score examples/ekyc-onboarding/")
    print("  itba portal examples/ekyc-onboarding/ -o /tmp/portal.html")
    print("  itba backlog examples/ekyc-onboarding/ --format linear -o /tmp/linear.csv")
    print("  itba doctor")


def run_doctor() -> int:
    checks: list[tuple[str, list[str]]] = [
        ("Skills 5-Component Parity", [sys.executable, str(ROOT / "scripts" / "validate_skills.py")]),
        ("Skills Single-Source Sync", [sys.executable, str(ROOT / "scripts" / "sync_skills.py"), "--check"]),
        ("CSV Knowledge Datasets", [sys.executable, str(ROOT / "scripts" / "validate_data.py")]),
        ("Trigger Routing Evals", [sys.executable, str(ROOT / "scripts" / "validate_triggers.py")]),
        ("Docs Catalog Freshness", [sys.executable, str(ROOT / "scripts" / "build_docs_site.py"), "--check"]),
        ("Local MCP Server Self-Test", [sys.executable, str(ROOT / "mcp" / "itba_mcp_server.py"), "--self-test"]),
    ]
    failed = 0
    print(f"=== ITBA Agent Skills Doctor (v{repo_version()}) ===")
    for label, cmd in checks:
        proc = subprocess.run(cmd, cwd=str(ROOT), capture_output=True, text=True)
        status = "PASS" if proc.returncode == 0 else "FAIL"
        summary = (proc.stdout.strip().splitlines()[-1] if proc.stdout.strip() else proc.stderr.strip().splitlines()[-1] if proc.stderr.strip() else "")
        print(f"[{status}] {label}: {summary}")
        if proc.returncode != 0:
            failed += 1
    if failed:
        print(f"\nDoctor finished with {failed} failed check(s).", file=sys.stderr)
        return 1
    print("\nAll doctor checks passed.")
    return 0


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if not args or args[0] in ("-h", "--help", "help"):
        print_help()
        return 0
    if args[0] in ("-v", "--version", "version"):
        print(f"itba-agent-skills {repo_version()}")
        return 0
    if args[0] == "doctor":
        return run_doctor()

    subcmd = args[0]
    rest = args[1:]
    if subcmd not in COMMANDS:
        print(f"[ERROR] Unknown command: '{subcmd}'. Run 'itba --help' to list commands.", file=sys.stderr)
        return 2

    target_script, _ = COMMANDS[subcmd]
    if not target_script.exists():
        print(f"[ERROR] Missing script: {target_script}", file=sys.stderr)
        return 1

    proc = subprocess.run([sys.executable, str(target_script), *rest], cwd=str(Path.cwd()))
    return proc.returncode


if __name__ == "__main__":
    sys.exit(main())
