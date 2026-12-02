# ITBA Agent Skills — Zero-Dependency Local MCP Server

Run [`mcp/itba_mcp_server.py`](itba_mcp_server.py) as a local **Model Context Protocol (MCP)** stdio server using pure Python 3 standard library (zero external packages, zero API keys).

## Exposed MCP Tools
1. **`search_knowledge`**: Multilingual BM25 search across all 9 CSV knowledge datasets (264 rules).
2. **`generate_blueprint`**: Offline domain-grounded & BABOK® v3 perspective-aware Master Blueprint generator.
3. **`list_skills`**: List all 31 self-contained 5-component skills for `en`, `vi`, `zh`, or `ja`.
4. **`validate_artifact`**: Invoke any skill's embedded deterministic Python validator directly.
5. **`audit_spec_directory`**: Run cross-artifact RTM traceability audit & coverage calculation.

## Quick Self-Test
```bash
python3 mcp/itba_mcp_server.py --self-test
```

## Drop-In Client Configuration

### Claude Desktop / Cursor / Windsurf / Antigravity
Add to your MCP configuration (`claude_desktop_config.json`, `.cursor/mcp.json`, or Antigravity MCP config):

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

See also [README.md](../README.md) and [docs/en/BABOK-V3-COVERAGE-MATRIX.md](../docs/en/BABOK-V3-COVERAGE-MATRIX.md).
