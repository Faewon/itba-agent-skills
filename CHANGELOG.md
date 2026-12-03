# Changelog

All notable changes to **`itba-agent-skills`** are documented in this file.

## [1.1.0] — 2026-12-03

### Highlights — Distribution, Daily Workflow Velocity & Enterprise Depth
- **Live Interactive GitHub Pages Catalog & Freshness Guard:**
  - Published live interactive catalog at `https://faewon.github.io/itba-agent-skills/` and fixed `scripts/build_docs_site.py` to populate all 50 BABOK® v3 technique names, purposes, mapped tasks, and skills cleanly.
  - Added `--check` freshness guard to [scripts/build_docs_site.py](scripts/build_docs_site.py) and enforced it in CI.
- **Unified Offline CLI, Windows Bootstrapper & Zero-Dep `pyproject.toml`:**
  - Added unified CLI router [scripts/itba.py](scripts/itba.py) (`search`, `blueprint`, `audit`, `rtm`, `portal`, `backlog`, `wiki`, `office`, `score`, `mcp`, `doctor`) and stdlib-only [pyproject.toml](pyproject.toml) exposing `itba` and `itba-mcp`.
  - Added zero-clone Windows PowerShell one-line bootstrapper [scripts/bootstrap.ps1](scripts/bootstrap.ps1).
- **Expanded Exporters & HTML Portal v1.1:**
  - Extended [scripts/export_backlog.py](scripts/export_backlog.py) with **Linear CSV** (`--format linear`), **GitHub Issues JSON** (`--format github`), and **Markdown Checklist** (`--format checklist`) alongside Jira & Azure DevOps.
  - Added [scripts/export_wiki.py](scripts/export_wiki.py) exporting spec packages to **Confluence Storage Format XHTML** (`--format confluence`) and **Notion-ready Markdown** (`--format notion`).
  - Upgraded [scripts/export_html_portal.py](scripts/export_html_portal.py) with automatic per-artifact **Skill Validator Quality Badges** (`PASS`/`FAIL`/`INFO`) and an offline **Change Impact Diff** tab (`--diff-base`).
- **Local MCP Server v1.1 (8 Tools + 4 Guided Prompts + Dynamic Skill Resources):**
  - Upgraded [mcp/itba_mcp_server.py](mcp/itba_mcp_server.py) from 5 → **8 tools** (added `score_spec_suite`, `export_rtm`, `export_backlog`), added **4 MCP Prompts** (`kickoff_project`, `draft_brd`, `audit_and_fix_specs`, `impact_change_request`), added `itba://evals/quality-rubrics`, and added dynamic resource template `itba://skills/{lang}/{skill_name}`.
- **Deterministic Spec Quality Scorecard & Adversarial Evals:**
  - Added [evals/quality-rubrics.json](evals/quality-rubrics.json) and [scripts/score_spec_suite.py](scripts/score_spec_suite.py) computing a **0–100 Quality Score (Grade A–F)** across 6 weighted dimensions with `--min-score` CI gate.
  - Added [tests/test_adversarial_specs.py](tests/test_adversarial_specs.py) verifying validators catch subtle BA anti-patterns (`FLOAT` currency, M:N ERD, dead-end states, vague NFRs, missing AI/Privacy/Event/ORR guardrails).
- **Enterprise Knowledge Base Expansion & 5th Verified Showcase:**
  - Expanded CSV knowledge base from **264 → 286 rows**: added 6 industry domains (`DOM-11`..`DOM-16`: Enterprise AI/RAG, PropTech, Manufacturing MES/IoT, GovTech, Travel/OTA, Telecom Billing), +8 NFR benchmarks (`NFR-23`..`NFR-30`), and +8 BA anti-patterns (`AP-33`..`AP-40`).
  - Added 5th end-to-end showcase `examples/ai-support-copilot/` (**100/100 Grade A**) covering all 4 next-gen enterprise skills (`ba-ai-agent-requirements`, `ba-compliance-privacy-spec`, `ba-event-architecture-spec`, `ba-release-readiness-training`), and enriched ZH & JA showcases with Strategy Analysis & full validator compliance (all 5 showcases ≥ 85/100).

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
