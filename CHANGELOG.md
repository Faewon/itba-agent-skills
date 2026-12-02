# Changelog

All notable changes to **`itba-agent-skills`** are documented in this file.

## [1.0.0] — 2026-12-01

### Highlights — Official v1.0.0 Release
- **31 Self-Contained 5-Component BABOK® v3 + Modern Enterprise Multilingual Skills (`124` packages across `skills/en/`, `skills/vi/`, `skills/zh/` & `skills/ja/`):**
  - Every skill strictly implements the 5-component `agentskills.io` layout (`SKILL.md` + `scripts/` + `references/` + `assets/` static JSON/CFG configs + `templates/` boilerplate outputs) in 100% CI-enforced EN / VI / ZH / JA parity.
  - Achieves **100% BABOK® Guide v3 coverage** across all 6 Knowledge Areas, 30 Tasks, 50 Techniques, 29 Underlying Competencies, and 5 Perspectives (see [docs/en/BABOK-V3-COVERAGE-MATRIX.md](docs/en/BABOK-V3-COVERAGE-MATRIX.md)) plus **4 Next-Gen Enterprise ITBA Skills**:
    - **Orchestration & BABOK Planning/Strategy:** `ba-project-orchestrator`, `ba-planning-governance`, `ba-strategy-analysis`, `ba-risk-analysis`
    - **Discovery & Analysis:** `ba-stakeholder-scope`, `ba-elicitation-plan`, `ba-meeting-minutes`, `ba-gap-ooa`, `ba-bpmn-architect`, `ba-brd-writer`, `ba-business-case-value`
    - **Functional & Decision Modeling:** `ba-srs-writer`, `ba-usecase-spec`, `ba-uml-state-activity`, `ba-user-story`, `ba-decision-rules-model`
    - **Technical Design & Prototype:** `ba-screen-ui-spec`, `ba-wireframe-prototype`, `ba-rbac-audit-spec`, `ba-erd-data-model`, `ba-api-integration-spec`
    - **Next-Gen Enterprise ITBA:** `ba-ai-agent-requirements`, `ba-compliance-privacy-spec`, `ba-event-architecture-spec`, `ba-release-readiness-training`
    - **Data, SQL & Migration:** `ba-sql-analytics-report`, `ba-data-migration-cutover`
    - **QA, Audit, Change & Post-Launch Evaluation:** `ba-spec-reviewer`, `ba-uat-test-suite`, `ba-change-request-impact`, `ba-solution-evaluation`
- **Offline Knowledge Engine (`data/*.csv` + `scripts/search.py` + `scripts/ba_blueprint.py`):**
  - 9 RFC-4180 validated CSV datasets (**264 structured rules** across **10 enterprise domains** & full BABOK® v3), zero-dependency EN/VI/ZH/JA BM25 search with CJK tokenization, and perspective-aware (`--perspective agile|bi|it|business-architecture|bpm`) BACCM Master Blueprint generator.
- **Zero-Dependency Daily ITBA Exporters & Local MCP Server:**
  - Word (`.docx`) & Excel (`.xlsx`) exporter ([scripts/export_office.py](scripts/export_office.py))
  - Jira & Azure DevOps CSV backlog exporter ([scripts/export_backlog.py](scripts/export_backlog.py))
  - Bi-Directional RTM Matrix generator in Markdown / CSV / HTML ([scripts/generate_rtm.py](scripts/generate_rtm.py))
  - Single-file offline interactive Spec Portal ([scripts/export_html_portal.py](scripts/export_html_portal.py)) & static catalog builder ([scripts/build_docs_site.py](scripts/build_docs_site.py))
  - Zero-dependency JSON-RPC 2.0 Local MCP Server ([mcp/itba_mcp_server.py](mcp/itba_mcp_server.py)) for Claude Desktop, Cursor, Windsurf & Antigravity
- **Deterministic Auditors, Trigger Evals & One-Line Installers:**
  - 31 multilingual embedded skill validators + root auditors (`State`, `ERD`, `Sequence`, `Draw.io XML`, `End-to-End RTM`, `CSV`, `5-Component Skill Linter`).
  - `evals/trigger-evals.json` & `scripts/validate_triggers.py` achieving **124/124 (100.0%)** EN/VI/ZH/JA top-1 trigger disambiguation accuracy.
  - Zero-clone one-line bootstrapper ([scripts/bootstrap.sh](scripts/bootstrap.sh)) plus local installers ([scripts/install.sh](scripts/install.sh), [scripts/install.ps1](scripts/install.ps1)) across 6 AI platforms.
- **4-Language Verified End-to-End Showcases:**
  - EN Digital Banking eKYC (`examples/ekyc-onboarding/` — **11 artifacts**), VI Healthcare Clinic (`examples/dat-lich-phong-kham/` — **8 artifacts**), ZH E-Commerce Checkout (`examples/zh-ecommerce-order/` — **5 artifacts**), and JA B2B SaaS Expense Approval (`examples/ja-expense-approval/` — **5 artifacts**).
