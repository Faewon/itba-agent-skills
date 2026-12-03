#!/usr/bin/env python3
"""
Zero-Dependency Local MCP (Model Context Protocol) Server for ITBA Agent Skills (v1.1.0).

Implements JSON-RPC 2.0 over stdio (protocolVersion 2024-11-05) using pure Python 3
standard library so Claude Desktop, Cursor, Windsurf, and Antigravity can invoke:
  Tools (8):
    - search_knowledge(query, domain="all", top_k=5)
    - generate_blueprint(query, project_name, perspective=None)
    - list_skills(lang="en")
    - validate_artifact(skill_name, file_path, allow_tbc=False)
    - audit_spec_directory(spec_dir, require_tc=False)
    - score_spec_suite(spec_dir)
    - export_rtm(spec_dir, format="markdown")
    - export_backlog(spec_dir, format="jira")
  Resources (3 static + 1 dynamic template):
    - itba://catalog/skills
    - itba://babok/matrix
    - itba://evals/quality-rubrics
    - itba://skills/{lang}/{skill_name}
  Prompts (4 guided workflows):
    - kickoff_project
    - draft_brd
    - audit_and_fix_specs
    - impact_change_request

Usage:
  python3 mcp/itba_mcp_server.py              # Run stdio MCP server
  python3 mcp/itba_mcp_server.py --self-test  # Run built-in protocol self-test
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from audit_spec_traceability import audit_traceability, collect_md_files  # noqa: E402
from ba_blueprint import build_blueprint  # noqa: E402
from export_backlog import export_backlog_csv  # noqa: E402
from generate_rtm import build_rtm_data, render_markdown as render_rtm_markdown  # noqa: E402
from score_spec_suite import score_spec_directory  # noqa: E402
from search import bm25_search  # noqa: E402
from validate_skills import parse_frontmatter  # noqa: E402

PROTOCOL_VERSION = "2024-11-05"
SERVER_INFO = {"name": "itba-agent-skills", "version": "1.1.0"}
SKILL_URI_RE = re.compile(r"^itba://skills/(en|vi|zh|ja)/([a-z0-9-]+)$")

TOOLS = [
    {
        "name": "search_knowledge",
        "description": "Search the 9-table offline ITBA & BABOK v3 CSV knowledge base using multilingual BM25.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "query": {"type": "string", "description": "Search keywords (EN/VI/ZH/JA)"},
                "domain": {
                    "type": "string",
                    "description": "all | domains | nfr | anti-patterns | glossary | checklist | tasks | techniques | competencies | perspectives",
                    "default": "all",
                },
                "top_k": {"type": "integer", "default": 5},
            },
            "required": ["query"],
        },
    },
    {
        "name": "generate_blueprint",
        "description": "Generate an offline domain-grounded & BABOK v3 perspective-aware ITBA Master Blueprint.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "query": {"type": "string", "description": "Domain description (e.g. online eKYC banking)"},
                "project_name": {"type": "string", "description": "Project title"},
                "perspective": {
                    "type": "string",
                    "description": "Optional BABOK perspective: agile | bi | it | business-architecture | bpm",
                },
            },
            "required": ["query", "project_name"],
        },
    },
    {
        "name": "list_skills",
        "description": "List all 31 self-contained 5-component ITBA skills for a given language (en|vi|zh|ja).",
        "inputSchema": {
            "type": "object",
            "properties": {"lang": {"type": "string", "enum": ["en", "vi", "zh", "ja"], "default": "en"}},
        },
    },
    {
        "name": "validate_artifact",
        "description": "Run a skill's deterministic Python validator against a specification file.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "skill_name": {"type": "string", "description": "Skill folder name (e.g. ba-brd-writer)"},
                "file_path": {"type": "string", "description": "Path to specification file"},
                "allow_tbc": {"type": "boolean", "default": False},
            },
            "required": ["skill_name", "file_path"],
        },
    },
    {
        "name": "audit_spec_directory",
        "description": "Run cross-artifact RTM traceability audit and return FR coverage metrics.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "spec_dir": {"type": "string", "description": "Directory containing Markdown specifications"},
                "require_tc": {"type": "boolean", "default": False},
            },
            "required": ["spec_dir"],
        },
    },
    {
        "name": "score_spec_suite",
        "description": "Compute a deterministic 0-100 Spec Quality Scorecard (Grade A-F) across 6 ITBA rubric dimensions.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "spec_dir": {"type": "string", "description": "Directory containing specification artifacts"},
            },
            "required": ["spec_dir"],
        },
    },
    {
        "name": "export_rtm",
        "description": "Generate a Bi-Directional Requirements Traceability Matrix (Markdown or JSON) from a spec directory.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "spec_dir": {"type": "string", "description": "Directory containing Markdown specifications"},
                "format": {"type": "string", "enum": ["markdown", "json"], "default": "markdown"},
            },
            "required": ["spec_dir"],
        },
    },
    {
        "name": "export_backlog",
        "description": "Export US/UC/FR/TC backlog items from a spec directory as Jira CSV, ADO CSV, Linear CSV, GitHub Issues JSON, or Markdown checklist.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "spec_dir": {"type": "string", "description": "Directory containing Markdown specifications"},
                "format": {
                    "type": "string",
                    "enum": ["jira", "ado", "linear", "github", "checklist"],
                    "default": "jira",
                },
            },
            "required": ["spec_dir"],
        },
    },
]

RESOURCES = [
    {
        "uri": "itba://catalog/skills",
        "name": "ITBA Agent Skills Catalog (JSON)",
        "mimeType": "application/json",
    },
    {
        "uri": "itba://babok/matrix",
        "name": "BABOK Guide v3 100% Coverage Matrix",
        "mimeType": "text/markdown",
    },
    {
        "uri": "itba://evals/quality-rubrics",
        "name": "ITBA 100-Point Specification Quality Rubric (JSON)",
        "mimeType": "application/json",
    },
]

RESOURCE_TEMPLATES = [
    {
        "uriTemplate": "itba://skills/{lang}/{skill_name}",
        "name": "ITBA Skill Instructions (SKILL.md)",
        "description": "Read the full SKILL.md instructions for any of the 31 skills in en, vi, zh, or ja.",
        "mimeType": "text/markdown",
    }
]

PROMPTS = [
    {
        "name": "kickoff_project",
        "description": "Start a new ITBA engagement with a domain-grounded BABOK v3 Master Blueprint and artifact plan.",
        "arguments": [
            {"name": "project_name", "description": "Project title", "required": True},
            {"name": "domain_query", "description": "Domain & feature description", "required": True},
            {"name": "perspective", "description": "agile | bi | it | business-architecture | bpm", "required": False},
            {"name": "lang", "description": "en | vi | zh | ja", "required": False},
        ],
    },
    {
        "name": "draft_brd",
        "description": "Draft a validated Business Requirements Document (BRD) with traceable OBJ/BR/FR/NFR IDs.",
        "arguments": [
            {"name": "project_name", "description": "Project title", "required": True},
            {"name": "brief", "description": "Stakeholder goals, constraints, and in/out scope", "required": True},
            {"name": "lang", "description": "en | vi | zh | ja", "required": False},
        ],
    },
    {
        "name": "audit_and_fix_specs",
        "description": "Run RTM traceability audit + 0-100 quality scorecard on a spec folder and remediate all gaps.",
        "arguments": [
            {"name": "spec_dir", "description": "Path to specification directory", "required": True},
        ],
    },
    {
        "name": "impact_change_request",
        "description": "Perform BABOK v3 Requirements Governance impact analysis for a proposed scope change.",
        "arguments": [
            {"name": "change_summary", "description": "Description of the requested change", "required": True},
            {"name": "spec_dir", "description": "Path to baseline specification directory", "required": True},
        ],
    },
]


def _resolve_path(raw: str) -> Path:
    p = Path(raw)
    return p if p.is_absolute() else (ROOT / p).resolve()


def _list_skills_data(lang: str = "en") -> list[dict[str, str]]:
    if lang not in ("en", "vi", "zh", "ja"):
        lang = "en"
    skills_dir = ROOT / "skills" / lang
    out = []
    for d in sorted(skills_dir.iterdir()):
        if not d.is_dir() or not (d / "SKILL.md").exists():
            continue
        fm, _ = parse_frontmatter((d / "SKILL.md").read_text(encoding="utf-8"))
        out.append(
            {
                "name": d.name,
                "lang": lang,
                "description": str((fm or {}).get("description", "")),
            }
        )
    return out


def _get_prompt(name: str, arguments: dict[str, Any]) -> dict[str, Any] | None:
    if name == "kickoff_project":
        project = str(arguments.get("project_name", "New ITBA Project"))
        domain = str(arguments.get("domain_query", "enterprise software"))
        perspective = str(arguments.get("perspective", "agile"))
        lang = str(arguments.get("lang", "en"))
        text = (
            f"Run an ITBA kickoff for '{project}' ({domain}) in language '{lang}' using BABOK perspective '{perspective}'.\n"
            f"1. Call `generate_blueprint(query={domain!r}, project_name={project!r}, perspective={perspective!r})`.\n"
            f"2. Call `search_knowledge(query={domain!r}, domain='anti-patterns', top_k=5)` to surface domain pitfalls.\n"
            f"3. Read `itba://skills/{lang}/ba-project-orchestrator` and propose the phased artifact delivery roadmap."
        )
        return {"description": f"Kickoff workflow for {project}", "messages": [{"role": "user", "content": {"type": "text", "text": text}}]}

    if name == "draft_brd":
        project = str(arguments.get("project_name", "Project"))
        brief = str(arguments.get("brief", ""))
        lang = str(arguments.get("lang", "en"))
        text = (
            f"Draft a complete BRD for '{project}' in language '{lang}'.\n"
            f"Brief: {brief}\n"
            f"1. Read `itba://skills/{lang}/ba-brd-writer` and follow its exact structure and ID rules (OBJ/BR/FR/NFR).\n"
            f"2. Call `search_knowledge` for domain controls and quantified NFR benchmarks.\n"
            f"3. Validate the saved file with `validate_artifact(skill_name='ba-brd-writer', file_path=...)`."
        )
        return {"description": f"BRD drafting workflow for {project}", "messages": [{"role": "user", "content": {"type": "text", "text": text}}]}

    if name == "audit_and_fix_specs":
        spec_dir = str(arguments.get("spec_dir", "."))
        text = (
            f"Audit the specification directory `{spec_dir}`:\n"
            f"1. Call `audit_spec_directory(spec_dir={spec_dir!r}, require_tc=True)`.\n"
            f"2. Call `score_spec_suite(spec_dir={spec_dir!r})`.\n"
            f"3. List every failing validator, orphan FR, unresolved TBC, and vague NFR, then propose concrete fixes to reach Grade A (>=90/100)."
        )
        return {"description": f"Audit and remediate {spec_dir}", "messages": [{"role": "user", "content": {"type": "text", "text": text}}]}

    if name == "impact_change_request":
        change = str(arguments.get("change_summary", ""))
        spec_dir = str(arguments.get("spec_dir", "."))
        text = (
            f"Assess change impact on `{spec_dir}` for CR: {change}\n"
            f"1. Call `export_rtm(spec_dir={spec_dir!r}, format='json')` to map impacted OBJ/BR/FR/UC/API/TC chains.\n"
            f"2. Read `itba://skills/en/ba-change-request-impact` and output a formal CR impact assessment with effort, risk, and regression test scope."
        )
        return {"description": f"Change Request impact analysis for {spec_dir}", "messages": [{"role": "user", "content": {"type": "text", "text": text}}]}

    return None


def _call_tool(name: str, arguments: dict[str, Any]) -> dict[str, Any]:
    if name == "search_knowledge":
        hits = bm25_search(
            str(arguments["query"]),
            domain=str(arguments.get("domain", "all")),
            top_k=int(arguments.get("top_k", 5)),
        )
        return {"content": [{"type": "text", "text": json.dumps(hits, ensure_ascii=False, indent=2)}]}

    if name == "generate_blueprint":
        ascii_box, md_doc = build_blueprint(
            str(arguments["query"]),
            project_name=str(arguments["project_name"]),
            perspective=arguments.get("perspective"),
        )
        return {"content": [{"type": "text", "text": f"{ascii_box}\n\n{md_doc}"}]}

    if name == "list_skills":
        data = _list_skills_data(str(arguments.get("lang", "en")))
        return {"content": [{"type": "text", "text": json.dumps(data, ensure_ascii=False, indent=2)}]}

    if name == "validate_artifact":
        skill = str(arguments["skill_name"])
        target = _resolve_path(str(arguments["file_path"]))
        scripts = sorted((ROOT / "skills" / "en" / skill / "scripts").glob("*.py"))
        if not scripts:
            return {"isError": True, "content": [{"type": "text", "text": f"Unknown skill or missing validator: {skill}"}]}
        sc = scripts[0]
        cmd = [sys.executable, str(sc), str(target)]
        if arguments.get("allow_tbc"):
            help_txt = subprocess.run([sys.executable, str(sc), "--help"], capture_output=True, text=True).stdout
            if "--allow-tbc" in help_txt:
                cmd.append("--allow-tbc")
        res = subprocess.run(cmd, capture_output=True, text=True, check=False)
        output = (res.stdout + "\n" + res.stderr).strip()
        return {"isError": res.returncode != 0, "content": [{"type": "text", "text": output}]}

    if name == "audit_spec_directory":
        spec_dir = _resolve_path(str(arguments["spec_dir"]))
        md_files = collect_md_files([str(spec_dir)])
        summary, errors = audit_traceability(md_files, require_tc=bool(arguments.get("require_tc", False)))
        rtm = build_rtm_data(spec_dir) if md_files else {}
        payload = {
            "audit_summary": summary,
            "errors": errors,
            "rtm_coverage": {
                "fr_total": rtm.get("fr_total", 0),
                "fr_uc_pct": rtm.get("fr_uc_pct", 0.0),
                "fr_tc_pct": rtm.get("fr_tc_pct", 0.0),
            },
        }
        return {"isError": bool(errors), "content": [{"type": "text", "text": json.dumps(payload, ensure_ascii=False, indent=2)}]}

    if name == "score_spec_suite":
        spec_dir = _resolve_path(str(arguments["spec_dir"]))
        try:
            report = score_spec_directory(spec_dir)
        except ValueError as exc:
            return {"isError": True, "content": [{"type": "text", "text": str(exc)}]}
        return {"content": [{"type": "text", "text": json.dumps(report, ensure_ascii=False, indent=2)}]}

    if name == "export_rtm":
        spec_dir = _resolve_path(str(arguments["spec_dir"]))
        fmt = str(arguments.get("format", "markdown"))
        try:
            data = build_rtm_data(spec_dir)
        except ValueError as exc:
            return {"isError": True, "content": [{"type": "text", "text": str(exc)}]}
        text = json.dumps(data, ensure_ascii=False, indent=2) if fmt == "json" else render_rtm_markdown(data)
        return {"content": [{"type": "text", "text": text}]}

    if name == "export_backlog":
        spec_dir = _resolve_path(str(arguments["spec_dir"]))
        fmt = str(arguments.get("format", "jira"))
        if fmt not in ("jira", "ado", "linear", "github", "checklist"):
            return {"isError": True, "content": [{"type": "text", "text": f"Unsupported backlog format: {fmt}"}]}
        with tempfile.TemporaryDirectory() as td:
            out_file = Path(td) / f"backlog.{fmt}"
            try:
                export_backlog_csv([str(spec_dir)], fmt, out_file)
            except ValueError as exc:
                return {"isError": True, "content": [{"type": "text", "text": str(exc)}]}
            return {"content": [{"type": "text", "text": out_file.read_text(encoding="utf-8")}]}

    return {"isError": True, "content": [{"type": "text", "text": f"Unknown tool: {name}"}]}


def handle_request(req: dict[str, Any]) -> dict[str, Any] | None:
    method = req.get("method")
    req_id = req.get("id")
    params = req.get("params") or {}

    if method == "notifications/initialized":
        return None
    if method == "initialize":
        return {
            "jsonrpc": "2.0",
            "id": req_id,
            "result": {
                "protocolVersion": PROTOCOL_VERSION,
                "serverInfo": SERVER_INFO,
                "capabilities": {"tools": {}, "resources": {}, "prompts": {}},
            },
        }
    if method == "ping":
        return {"jsonrpc": "2.0", "id": req_id, "result": {}}
    if method == "tools/list":
        return {"jsonrpc": "2.0", "id": req_id, "result": {"tools": TOOLS}}
    if method == "tools/call":
        res = _call_tool(str(params.get("name", "")), dict(params.get("arguments") or {}))
        return {"jsonrpc": "2.0", "id": req_id, "result": res}
    if method == "resources/list":
        return {"jsonrpc": "2.0", "id": req_id, "result": {"resources": RESOURCES}}
    if method == "resources/templates/list":
        return {"jsonrpc": "2.0", "id": req_id, "result": {"resourceTemplates": RESOURCE_TEMPLATES}}
    if method == "resources/read":
        uri = str(params.get("uri", ""))
        if uri == "itba://catalog/skills":
            txt = json.dumps(_list_skills_data("en"), ensure_ascii=False, indent=2)
            return {"jsonrpc": "2.0", "id": req_id, "result": {"contents": [{"uri": uri, "mimeType": "application/json", "text": txt}]}}
        if uri == "itba://babok/matrix":
            txt = (ROOT / "docs" / "en" / "BABOK-V3-COVERAGE-MATRIX.md").read_text(encoding="utf-8")
            return {"jsonrpc": "2.0", "id": req_id, "result": {"contents": [{"uri": uri, "mimeType": "text/markdown", "text": txt}]}}
        if uri == "itba://evals/quality-rubrics":
            txt = (ROOT / "evals" / "quality-rubrics.json").read_text(encoding="utf-8")
            return {"jsonrpc": "2.0", "id": req_id, "result": {"contents": [{"uri": uri, "mimeType": "application/json", "text": txt}]}}
        m = SKILL_URI_RE.match(uri)
        if m:
            lang, skill_name = m.group(1), m.group(2)
            md_path = ROOT / "skills" / lang / skill_name / "SKILL.md"
            if md_path.exists():
                return {
                    "jsonrpc": "2.0",
                    "id": req_id,
                    "result": {
                        "contents": [{"uri": uri, "mimeType": "text/markdown", "text": md_path.read_text(encoding="utf-8")}]
                    },
                }
        return {"jsonrpc": "2.0", "id": req_id, "error": {"code": -32602, "message": f"Unknown resource URI: {uri}"}}

    if method == "prompts/list":
        return {"jsonrpc": "2.0", "id": req_id, "result": {"prompts": PROMPTS}}
    if method == "prompts/get":
        pname = str(params.get("name", ""))
        pargs = dict(params.get("arguments") or {})
        prompt_res = _get_prompt(pname, pargs)
        if prompt_res is None:
            return {"jsonrpc": "2.0", "id": req_id, "error": {"code": -32602, "message": f"Unknown prompt: {pname}"}}
        return {"jsonrpc": "2.0", "id": req_id, "result": prompt_res}

    if req_id is None:
        return None
    return {"jsonrpc": "2.0", "id": req_id, "error": {"code": -32601, "message": f"Method not found: {method}"}}


def run_self_test() -> int:
    r1 = handle_request({"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}})
    assert r1 and r1["result"]["serverInfo"]["name"] == "itba-agent-skills"
    assert "prompts" in r1["result"]["capabilities"]
    r2 = handle_request({"jsonrpc": "2.0", "id": 2, "method": "tools/list", "params": {}})
    assert r2 and len(r2["result"]["tools"]) == 8
    r3 = handle_request({"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "list_skills", "arguments": {"lang": "en"}}})
    skills = json.loads(r3["result"]["content"][0]["text"])
    assert len(skills) >= 31, f"Expected >= 31 skills, got {len(skills)}"
    r4 = handle_request({"jsonrpc": "2.0", "id": 4, "method": "tools/call", "params": {"name": "search_knowledge", "arguments": {"query": "balanced scorecard", "domain": "techniques", "top_k": 2}}})
    assert "10.3" in r4["result"]["content"][0]["text"]
    r5 = handle_request({"jsonrpc": "2.0", "id": 5, "method": "tools/call", "params": {"name": "audit_spec_directory", "arguments": {"spec_dir": "examples/ekyc-onboarding", "require_tc": True}}})
    assert not r5["result"].get("isError")
    r6 = handle_request({"jsonrpc": "2.0", "id": 6, "method": "tools/call", "params": {"name": "score_spec_suite", "arguments": {"spec_dir": "examples/ekyc-onboarding"}}})
    score_data = json.loads(r6["result"]["content"][0]["text"])
    assert score_data["total_score"] >= 80, f"Unexpected low score: {score_data['total_score']}"
    r7 = handle_request({"jsonrpc": "2.0", "id": 7, "method": "prompts/list", "params": {}})
    assert r7 and len(r7["result"]["prompts"]) == 4
    r8 = handle_request({"jsonrpc": "2.0", "id": 8, "method": "resources/read", "params": {"uri": "itba://skills/en/ba-brd-writer"}})
    assert r8 and "ba-brd-writer" in r8["result"]["contents"][0]["text"]
    print(
        f"[PASS] MCP server self-test passed (8 tools, 4 prompts, 3+1 resources, "
        f"{len(skills)} skills indexed, eKYC score={score_data['total_score']}/100, 0 errors)"
    )
    return 0


def serve_stdio() -> int:
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            req = json.loads(line)
        except json.JSONDecodeError as exc:
            err = {"jsonrpc": "2.0", "id": None, "error": {"code": -32700, "message": str(exc)}}
            sys.stdout.write(json.dumps(err, ensure_ascii=False) + "\n")
            sys.stdout.flush()
            continue
        resp = handle_request(req)
        if resp is not None:
            sys.stdout.write(json.dumps(resp, ensure_ascii=False) + "\n")
            sys.stdout.flush()
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="ITBA Agent Skills Zero-Dependency Local MCP Server")
    parser.add_argument("--self-test", action="store_true", help="Run built-in JSON-RPC self-test and exit")
    args = parser.parse_args()
    if args.self_test:
        return run_self_test()
    return serve_stdio()


if __name__ == "__main__":
    sys.exit(main())
