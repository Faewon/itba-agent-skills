#!/usr/bin/env python3
"""
Zero-Dependency Local MCP (Model Context Protocol) Server for ITBA Agent Skills.

Implements JSON-RPC 2.0 over stdio (protocolVersion 2024-11-05) using pure Python 3
standard library so Claude Desktop, Cursor, Windsurf, and Antigravity can invoke:
  - search_knowledge(query, domain="all", top_k=5)
  - generate_blueprint(query, project_name, perspective=None)
  - list_skills(lang="en")
  - validate_artifact(skill_name, file_path, allow_tbc=False)
  - audit_spec_directory(spec_dir, require_tc=False)

Usage:
  python3 mcp/itba_mcp_server.py              # Run stdio MCP server
  python3 mcp/itba_mcp_server.py --self-test  # Run built-in protocol self-test
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from audit_spec_traceability import audit_traceability, collect_md_files  # noqa: E402
from ba_blueprint import build_blueprint  # noqa: E402
from generate_rtm import build_rtm_data  # noqa: E402
from search import bm25_search  # noqa: E402
from validate_skills import parse_frontmatter  # noqa: E402

PROTOCOL_VERSION = "2024-11-05"
SERVER_INFO = {"name": "itba-agent-skills", "version": "1.0.0"}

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
]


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
        target = Path(str(arguments["file_path"]))
        if not target.is_absolute():
            target = (ROOT / target).resolve()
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
        spec_dir = Path(str(arguments["spec_dir"]))
        if not spec_dir.is_absolute():
            spec_dir = (ROOT / spec_dir).resolve()
        md_files = collect_md_files([str(spec_dir)])
        summary, errors = audit_traceability(md_files, require_tc=bool(arguments.get("require_tc", False)))
        rtm = build_rtm_data(spec_dir) if md_files else {}
        payload = {"audit_summary": summary, "errors": errors, "rtm_coverage": {"fr_total": rtm.get("fr_total", 0), "fr_uc_pct": rtm.get("fr_uc_pct", 0.0), "fr_tc_pct": rtm.get("fr_tc_pct", 0.0)}}
        return {"isError": bool(errors), "content": [{"type": "text", "text": json.dumps(payload, ensure_ascii=False, indent=2)}]}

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
                "capabilities": {"tools": {}, "resources": {}},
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
    if method == "resources/read":
        uri = str(params.get("uri", ""))
        if uri == "itba://catalog/skills":
            txt = json.dumps(_list_skills_data("en"), ensure_ascii=False, indent=2)
            return {"jsonrpc": "2.0", "id": req_id, "result": {"contents": [{"uri": uri, "mimeType": "application/json", "text": txt}]}}
        if uri == "itba://babok/matrix":
            txt = (ROOT / "docs" / "en" / "BABOK-V3-COVERAGE-MATRIX.md").read_text(encoding="utf-8")
            return {"jsonrpc": "2.0", "id": req_id, "result": {"contents": [{"uri": uri, "mimeType": "text/markdown", "text": txt}]}}
        return {"jsonrpc": "2.0", "id": req_id, "error": {"code": -32602, "message": f"Unknown resource URI: {uri}"}}

    if req_id is None:
        return None
    return {"jsonrpc": "2.0", "id": req_id, "error": {"code": -32601, "message": f"Method not found: {method}"}}


def run_self_test() -> int:
    r1 = handle_request({"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}})
    assert r1 and r1["result"]["serverInfo"]["name"] == "itba-agent-skills"
    r2 = handle_request({"jsonrpc": "2.0", "id": 2, "method": "tools/list", "params": {}})
    assert r2 and len(r2["result"]["tools"]) == 5
    r3 = handle_request({"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "list_skills", "arguments": {"lang": "en"}}})
    skills = json.loads(r3["result"]["content"][0]["text"])
    assert len(skills) >= 31, f"Expected >= 31 skills, got {len(skills)}"
    r4 = handle_request({"jsonrpc": "2.0", "id": 4, "method": "tools/call", "params": {"name": "search_knowledge", "arguments": {"query": "balanced scorecard", "domain": "techniques", "top_k": 2}}})
    assert "10.3" in r4["result"]["content"][0]["text"]
    r5 = handle_request({"jsonrpc": "2.0", "id": 5, "method": "tools/call", "params": {"name": "audit_spec_directory", "arguments": {"spec_dir": "examples/ekyc-onboarding", "require_tc": True}}})
    assert not r5["result"].get("isError")
    print(f"[PASS] MCP server self-test passed (5 tools, {len(skills)} skills indexed, 0 errors)")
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
