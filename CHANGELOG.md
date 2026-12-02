# Changelog

All notable changes to **`itba-agent-skills`** are documented in this file.

## [1.0.0] — 2026-12-01

### Highlights — Official v1.0.0 Release
- **27 Self-Contained 5-Component BABOK® v3 Multilingual Skills (`108` packages across `skills/en/`, `skills/vi/`, `skills/zh/` & `skills/ja/`):**
  - Every skill strictly implements the 5-component `agentskills.io` layout (`SKILL.md` + `scripts/` + `references/` + `assets/` static JSON/CFG configs + `templates/` boilerplate outputs) in 100% CI-enforced EN / VI / ZH / JA parity.
  - Achieves **100% BABOK® Guide v3 coverage** across all 6 Knowledge Areas, 30 Tasks, 50 Techniques, 29 Underlying Competencies, and 5 Perspectives (see [docs/en/BABOK-V3-COVERAGE-MATRIX.md](docs/en/BABOK-V3-COVERAGE-MATRIX.md)):
    - **Orchestration & BABOK Planning/Strategy:** `ba-project-orchestrator`, `ba-planning-governance`, `ba-strategy-analysis`, `ba-risk-analysis`
    - **Discovery & Analysis:** `ba-stakeholder-scope`, `ba-elicitation-plan`, `ba-meeting-minutes`, `ba-gap-ooa`, `ba-bpmn-architect`, `ba-brd-writer`, `ba-business-case-value`
    - **Functional & Decision Modeling:** `ba-srs-writer`, `ba-usecase-spec`, `ba-uml-state-activity`, `ba-user-story`, `ba-decision-rules-model`
    - **Technical Design & Prototype:** `ba-screen-ui-spec`, `ba-wireframe-prototype`, `ba-rbac-audit-spec`, `ba-erd-data-model`, `ba-api-integration-spec`
    - **Data, SQL & Migration:** `ba-sql-analytics-report`, `ba-data-migration-cutover`
    - **QA, Audit, Change & Post-Launch Evaluation:** `ba-spec-reviewer`, `ba-uat-test-suite`, `ba-change-request-impact`, `ba-solution-evaluation`
- **Offline Knowledge Engine (`data/*.csv` + `scripts/search.py` + `scripts/ba_blueprint.py`):**
  - 9 RFC-4180 validated CSV datasets (**264 structured rules** across **10 enterprise domains** & full BABOK® v3), zero-dependency EN/VI/ZH/JA BM25 search with CJK tokenization, and perspective-aware (`--perspective agile|bi|it|business-architecture|bpm`) BACCM Master Blueprint generator.
- **Zero-Dependency Office Exporter ([scripts/export_office.py](scripts/export_office.py)):**
  - Converts Markdown specifications directly into valid OpenXML **Word (`.docx`)** and multi-sheet **Excel (`.xlsx`)** files offline.
- **Deterministic Auditors, Trigger Evals & Cross-Platform Installers:**
  - 27 multilingual embedded skill validators + root auditors (`State`, `ERD`, `Sequence`, `Draw.io XML`, `End-to-End RTM`, `CSV`, `5-Component Skill Linter`).
  - `evals/trigger-evals.json` & `scripts/validate_triggers.py` achieving **108/108 (100.0%)** EN/VI/ZH/JA top-1 trigger disambiguation accuracy.
  - Multi-platform installers supporting selective `--skill` / `--list` for macOS/Linux ([scripts/install.sh](scripts/install.sh)) and Windows PowerShell ([scripts/install.ps1](scripts/install.ps1)) across 6 AI platforms.
- **End-to-End Showcases:**
  - English Banking eKYC showcase (`examples/ekyc-onboarding/` — **11 verified artifacts**, including `strategy-analysis.md`, `business-case.md`, and `solution-evaluation.md`) and Vietnamese Healthcare Clinic showcase (`examples/dat-lich-phong-kham/` — 5 verified artifacts).
