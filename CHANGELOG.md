# Changelog

All notable changes to **`itba-agent-skills`** are documented in this file.

## [1.0.0] — 2026-12-01

### Highlights — Official v1.0.0 Release
- **21 Self-Contained 5-Component Bilingual Skills (`42` packages across `skills/en/` & `skills/vi/`):**
  - Every skill strictly implements the 5-component `agentskills.io` layout (`SKILL.md` + `scripts/` + `references/` + `assets/` static JSON/CFG configs + `templates/` boilerplate outputs) in 100% CI-enforced EN ↔ VI parity.
  - Covers the complete 7-phase SDLC & 6 BABOK v3 Knowledge Areas:
    - **Orchestration:** `ba-project-orchestrator`
    - **Discovery & Analysis:** `ba-stakeholder-scope`, `ba-elicitation-plan`, `ba-meeting-minutes`, `ba-gap-ooa`, `ba-bpmn-architect`, `ba-brd-writer`
    - **Functional Modeling:** `ba-srs-writer`, `ba-usecase-spec`, `ba-uml-state-activity`, `ba-user-story`
    - **Technical Design & Prototype:** `ba-screen-ui-spec`, `ba-wireframe-prototype`, `ba-rbac-audit-spec`, `ba-erd-data-model`, `ba-api-integration-spec`
    - **Data, SQL & Migration:** `ba-sql-analytics-report`, `ba-data-migration-cutover`
    - **QA, Audit & Change Governance:** `ba-spec-reviewer`, `ba-uat-test-suite`, `ba-change-request-impact`
- **Offline Knowledge Engine (`data/*.csv` + `scripts/search.py` + `scripts/ba_blueprint.py`):**
  - 5 RFC-4180 validated CSV datasets (**96 structured rules** across **10 enterprise domains**), zero-dependency EN/VI diacritic-insensitive BM25 search, and Master Blueprint generator with domain-aware Skill Pipeline recommendations.
- **Zero-Dependency Office Exporter ([scripts/export_office.py](scripts/export_office.py)):**
  - Converts Markdown specifications directly into valid OpenXML **Word (`.docx`)** and multi-sheet **Excel (`.xlsx`)** files offline.
- **Deterministic Auditors, Trigger Evals & Cross-Platform Installers:**
  - 21 embedded skill validators + root auditors (`State`, `ERD`, `Sequence`, `Draw.io XML`, `End-to-End RTM`, `CSV`, `5-Component Skill Linter`).
  - `evals/trigger-evals.json` & `scripts/validate_triggers.py` achieving **42/42 (100.0%)** EN/VI top-1 trigger disambiguation accuracy.
  - Multi-platform installers supporting selective `--skill` / `--list` for macOS/Linux ([scripts/install.sh](scripts/install.sh)) and Windows PowerShell ([scripts/install.ps1](scripts/install.ps1)) across 6 AI platforms.
- **Bilingual End-to-End Showcases:**
  - English Banking eKYC showcase (`examples/ekyc-onboarding/` — 8 verified artifacts) and Vietnamese Healthcare Clinic showcase (`examples/dat-lich-phong-kham/` — 5 verified artifacts).
