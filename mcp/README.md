# ITBA Agent Skills — Zero-Dependency Local MCP Server (`v1.1.0`)

`mcp/itba_mcp_server.py` implements the **Model Context Protocol (JSON-RPC 2.0 over stdio)** using **pure Python 3 standard library** (zero `pip install` or `npm install` required).

## Exposed Tools (8)

| Tool | Purpose |
|---|---|
| `search_knowledge` | Search all 9 offline ITBA & BABOK® v3 CSV datasets using multilingual BM25 |
| `generate_blueprint` | Generate a domain-grounded & BABOK perspective-aware ITBA Master Blueprint |
| `list_skills` | List all 31 self-contained 5-component ITBA skills (`en` / `vi` / `zh` / `ja`) |
| `validate_artifact` | Run any skill's deterministic Python validator against a specification file |
| `audit_spec_directory` | Run cross-artifact RTM traceability audit and return FR coverage metrics |
| `score_spec_suite` | Compute a deterministic **0–100 Spec Quality Scorecard** (Grade A–F) across 6 rubric dimensions |
| `export_rtm` | Generate a Bi-Directional RTM (`markdown` or `json`) directly from a spec directory |
| `export_backlog` | Export `US/UC/FR/TC` work items to `jira`, `ado`, `linear`, `github`, or `checklist` format |

## Exposed Prompts (4 Guided Workflows)

- `kickoff_project` — Domain blueprint + anti-pattern lookup + phased artifact roadmap
- `draft_brd` — Guided BRD drafting with `ba-brd-writer` rules & validator check
- `audit_and_fix_specs` — RTM audit + 0–100 scorecard + gap remediation plan
- `impact_change_request` — BABOK® v3 Requirements Governance change-impact assessment

## Exposed Resources & Dynamic Templates

- `itba://catalog/skills` — Full 31-skill catalog (JSON)
- `itba://babok/matrix` — 100% BABOK® Guide v3 Coverage Matrix (Markdown)
- `itba://evals/quality-rubrics` — 100-Point Specification Quality Rubric (JSON)
- `itba://skills/{lang}/{skill_name}` — Read any of the 124 localized `SKILL.md` files on demand (e.g., `itba://skills/vi/ba-brd-writer`)

## Verify Locally

```bash
python3 mcp/itba_mcp_server.py --self-test
```

## Client Configuration (Claude Desktop / Cursor / Windsurf / Antigravity)

```json
{
  "mcpServers": {
    "itba-agent-skills": {
      "command": "python3",
      "args": ["/ABSOLUTE/PATH/TO/itba-agent-skills/mcp/itba_mcp_server.py"]
    }
  }
}
```
