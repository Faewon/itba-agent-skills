## Summary
Describe the skills, scripts, CSV data, or documentation updated in this PR.

## Verification Checklist
- [ ] `python3 scripts/validate_skills.py` passes with 0 errors (4-language 5-component parity)
- [ ] `python3 scripts/validate_data.py` passes with 0 errors (RFC-4180 CSV integrity)
- [ ] `python3 scripts/validate_triggers.py` achieves 100.0% top-1 accuracy
- [ ] `python3 mcp/itba_mcp_server.py --self-test` passes
- [ ] `python3 -m unittest discover -s tests -v` passes with 0 failures
