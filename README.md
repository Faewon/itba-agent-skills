<div align="center">

<img src="assets/banner.png" alt="ITBA Agent Skills Banner" width="100%"/>

# ITBA Agent Skills

**Complete 31-Skill BABOK® v3 + Modern Enterprise Multilingual (EN / VI / 简体中文 / 日本語 — 124 Packages) 5-Component Agent Skills Suite, Local MCP Server, Offline Knowledge Engine & Jira/ADO/RTM/HTML/Word/Excel Exporters**

*Turn raw stakeholder briefs into Strategy & Business Cases, traceable BRDs, IEEE 29148 SRS, BPMN 2.0 Draw.io XML, Crow's Foot ERDs, OpenAPI & AsyncAPI Event contracts, AI/LLM Agent specs, DPIA Privacy specs, interactive HTML wireframes, RBAC/SoD matrices, SQL reconciliation specs, UAT suites, Go-Live ORR plans, and Jira/Word/Excel/HTML handover packs across 6 AI coding platforms.*

<br/>

<p align="center">
  <a href="https://agentskills.io"><img src="https://img.shields.io/badge/Standard-agentskills.io%20(5--Component)-0284C7.svg?style=for-the-badge" alt="agentskills.io Standard"/></a>
  <a href="#skill-catalog-31-skills--4-languages--124-packages"><img src="https://img.shields.io/badge/Skills-31%20x%204%20Langs%20(124%20Packages)-059669.svg?style=for-the-badge" alt="31 Multilingual Skills"/></a>
  <a href="#offline-knowledge-engine--blueprint-preview"><img src="https://img.shields.io/badge/BABOK_v3_KB-286%20Rules%20(16%20Domains)-111827.svg?style=for-the-badge" alt="286 Structured Rules"/></a>
  <a href="mcp/README.md"><img src="https://img.shields.io/badge/MCP_Server-8%20Tools%20%2B%204%20Prompts-7C3AED.svg?style=for-the-badge" alt="Local MCP Server"/></a>
  <a href="https://faewon.github.io/itba-agent-skills/"><img src="https://img.shields.io/badge/Live_Catalog-GitHub%20Pages-0284C7.svg?style=for-the-badge" alt="Live Interactive Catalog"/></a>
  <a href=".github/workflows/skills-checks.yml"><img src="https://img.shields.io/badge/CI-GitHub%20Actions-475569.svg?style=for-the-badge&logo=githubactions&logoColor=white" alt="GitHub Actions CI"/></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-059669.svg?style=for-the-badge" alt="MIT License"/></a>
</p>

[![M8ven Score](https://m8ven.ai/badge/mcp/faewon-itba-agent-skills-xvtq4g?v=e6888d72f7dfed66630088f2d1f6d03d)](https://m8ven.ai/mcp/faewon-itba-agent-skills-xvtq4g?s=readme)

**Language:** **English** | [Tiếng Việt](README.vi.md) | [简体中文](README.zh.md) | [日本語](README.ja.md) | [Live Interactive Catalog](https://faewon.github.io/itba-agent-skills/)

[Blueprint Preview](#offline-knowledge-engine--blueprint-preview) •
[Skill Catalog (31)](#skill-catalog-31-skills--4-languages--124-packages) •
[BABOK v3 Matrix](docs/en/BABOK-V3-COVERAGE-MATRIX.md) •
[Local MCP Server](mcp/README.md) •
[Exporters (Jira / RTM / Portal / Office)](#offline-word-docx--excel-xlsx-export) •
[Installation](#multi-platform-installation) •
[Testing & CI](#validation--ci) •
[Changelog](CHANGELOG.md) •
[Contributing](CONTRIBUTING.md)

</div>

---

> [!IMPORTANT]
> **WHY ITBA AGENT SKILLS?**
>
> Ad-hoc AI prompts fail on real enterprise IT Business Analysis & System Analysis: every new chat forgets your 10-column `Stakeholder Register`, blurs undecided proposals into confirmed decisions, writes unmeasurable NFRs (*"fast, secure"*), uses `FLOAT` on monetary columns, allows Maker = Checker self-approval in RBAC, or hallucinates policies instead of flagging `[TO BE CONFIRMED]`.
>
> **ITBA Agent Skills v1.1** packages **31 self-contained BABOK® v3 + Modern Enterprise 5-component skills** (100% parity across English, Vietnamese, Simplified Chinese & Japanese — **124 portable packages**), a **9-table CSV Knowledge Base (286 verified rules across 16 enterprise domains)** with an **offline BM25 search & perspective-aware blueprint engine**, a **unified offline CLI (`itba`)**, an **8-tool + 4-prompt zero-dependency Local MCP Server**, a **0–100 Spec Quality Scorecard**, **Word/Excel/Jira/ADO/Linear/GitHub/Confluence/Notion/RTM/HTML Portal exporters**, and **deterministic Python validators** across the entire SDLC.

---

## Complete 5-Component Skill Anatomy

Every single skill package across `skills/en/`, `skills/vi/`, `skills/zh/`, and `skills/ja/` follows the complete 5-component layout so it runs standalone anywhere without broken relative links:

```text
<skill-name>/
├── SKILL.md            # Required: YAML metadata + workflow instructions (<= 500 lines)
├── scripts/            # Executable Python 3 stdlib validators (0 external dependencies, --help & exit 0/1)
├── references/         # Extra docs, engineering rules, rubrics, and worked examples (1-level deep)
├── assets/             # Static files, JSON schemas, regex/style presets, and domain configs
└── templates/          # Clean boilerplate & output templates (.md, .drawio, .puml, .yaml, .sql)
```

---

## Offline Knowledge Engine & Blueprint Preview

Generate a domain-grounded **ITBA Master Blueprint** offline in one command (zero API keys, pure Python standard library):

```bash
python3 scripts/ba_blueprint.py "online eKYC banking onboarding" --project "Digital Bank eKYC" --perspective it --persist ./ba-spec
```

```text
+--------------------------------------------------------------------------------------+
| ITBA MASTER BLUEPRINT: DIGITAL BANK EKYC                                             |
| DOMAIN: Digital Banking eKYC Onboarding (Finance)  |  ID: DOM-01                     |
+--------------------------------------------------------------------------------------+
|                                                                                      |
|   CHANNEL SPLIT:                                                                     |
|      Customer Mobile App (self-service eKYC) vs. Ops Portal (Verify ->               |
|      Approve/Reject, standardized reason codes, Audit Log)                           |
|                                                                                      |
|   KEY STAKEHOLDERS:                                                                  |
|      Sponsor (Head of Digital); Product Owner; Ops Verification Staff; Compliance &  |
|      Risk; Core Banking & eKYC IT; Retail Customers                                  |
|                                                                                      |
|   CORE OOA OBJECTS:                                                                  |
|      Customer; OnboardingApplication; IdentityDocument; PaymentAccount; AuditLog     |
|                                                                                      |
|   MANDATORY CONTROLS:                                                                |
|      Liveness anti-spoofing; TLS 1.3 + AES-256 PII encryption; Maker-Checker 4-eyes  |
|      approval; immutable Audit Log; Idempotency Key on submission                    |
|                                                                                      |
|   QUANTIFIED NFR TARGETS:                                                            |
|      - [NFR-06 Security PII] TLS 1.3 in transit; AES-256 at rest for PII (National   |
|        ID, phone, DOB); zero plaintext PII in application logs                       |
|      - [NFR-08 Auditability] Immutable Audit Log recording actor_id, role, action,   |
|        entity_id, before/after state, timestamp (UTC), and IP/Device ID              |
|                                                                                      |
|   PRE-DELIVERY QUALITY GATES:                                                        |
|      [ ] (Critical) Zero dead-end states, zero unreachable states, and explicit      |
|          timeout/cancel/reject transitions                                           |
|      [ ] (Critical) Every Must-Have FR-xx has a unique ID and maps to at least one   |
|          UC-xx or US-xx                                                              |
|                                                                                      |
+--------------------------------------------------------------------------------------+
```

Query any knowledge table directly with Vietnamese diacritic-insensitive BM25 search:

```bash
python3 scripts/search.py "đặt lịch phòng khám" --domain domains --top 2
python3 scripts/search.py "decimal erd float money" --domain anti-patterns --top 3
python3 scripts/search.py "maker checker sod" --domain glossary --top 3
```

---

## Skill Catalog (31 Skills × 4 Languages = 124 Packages)

Ships **31 BABOK® v3 + Modern Enterprise 5-component skills** (`100%` coverage of all 30 tasks, 50 techniques, 29 competencies & 5 perspectives — see [BABOK-V3-COVERAGE-MATRIX.md](docs/en/BABOK-V3-COVERAGE-MATRIX.md) + 4 modern enterprise ITBA skills) localized at **100% parity across EN, VI, ZH & JA** (**124 total packages**):

| SDLC Phase | Skill | Core Deliverable & Guardrails | Embedded Validator (`scripts/`) | EN | VI | ZH | JA |
| :---: | :--- | :--- | :--- | :-: | :-: | :-: | :-: |
| **0. Autopilot** | **`ba-project-orchestrator`** | End-to-end 6-Gate BA coordinator selecting Greenfield / Migration / CR track & tracking `ba-spec/MASTER.md` | `validate_master_tracker.py` | [EN](skills/en/ba-project-orchestrator/SKILL.md) | [VI](skills/vi/ba-project-orchestrator/SKILL.md) | [ZH](skills/zh/ba-project-orchestrator/SKILL.md) | [JA](skills/ja/ba-project-orchestrator/SKILL.md) |
| **1. Discovery** | **`ba-stakeholder-scope`** | 4-quadrant Power–Interest Matrix, 10-col `Stakeholder Register` (`Strategy Owner = delivery team`), App vs. Ops scope | `validate_stakeholder_register.py` | [EN](skills/en/ba-stakeholder-scope/SKILL.md) | [VI](skills/vi/ba-stakeholder-scope/SKILL.md) | [ZH](skills/zh/ba-stakeholder-scope/SKILL.md) | [JA](skills/ja/ba-stakeholder-scope/SKILL.md) |
| **1. Discovery** | **`ba-elicitation-plan`** | Pre-interview BABOK technique plan, document analysis gaps, role-segmented open probing question bank (`Q-xx`) | `validate_elicitation_plan.py` | [EN](skills/en/ba-elicitation-plan/SKILL.md) | [VI](skills/vi/ba-elicitation-plan/SKILL.md) | [ZH](skills/zh/ba-elicitation-plan/SKILL.md) | [JA](skills/ja/ba-elicitation-plan/SKILL.md) |
| **1. Discovery** | **`ba-meeting-minutes`** | Elicitation MoM separating `DEC-xx`, owner+deadline Action Items, `[TO BE CONFIRMED]` `OQ-xx`, and client confirmation email | `validate_mom.py` | [EN](skills/en/ba-meeting-minutes/SKILL.md) | [VI](skills/vi/ba-meeting-minutes/SKILL.md) | [ZH](skills/zh/ba-meeting-minutes/SKILL.md) | [JA](skills/ja/ba-meeting-minutes/SKILL.md) |
| **2. Analysis** | **`ba-gap-ooa`** | 5-dimension As-Is/To-Be GAP Analysis + 5-step OOA separating external `Actors` from persistent `Objects` | `validate_gap_ooa.py` | [EN](skills/en/ba-gap-ooa/SKILL.md) | [VI](skills/vi/ba-gap-ooa/SKILL.md) | [ZH](skills/zh/ba-gap-ooa/SKILL.md) | [JA](skills/ja/ba-gap-ooa/SKILL.md) |
| **2. Analysis** | **`ba-bpmn-architect`** | BPMN 2.0 (White-box vs. Black-box Pools, Sequence vs. Message Flows, Transactions) → editable `.drawio` XML | `validate_drawio_xml.py` | [EN](skills/en/ba-bpmn-architect/SKILL.md) | [VI](skills/vi/ba-bpmn-architect/SKILL.md) | [ZH](skills/zh/ba-bpmn-architect/SKILL.md) | [JA](skills/ja/ba-bpmn-architect/SKILL.md) |
| **2. Analysis** | **`ba-brd-writer`** | Traceable BRDs (`OBJ/BR/FR/NFR`), MoSCoW (`Must <= 70%`), quantified NFRs, and Security/PII pushback gates | `validate_brd.py` | [EN](skills/en/ba-brd-writer/SKILL.md) | [VI](skills/vi/ba-brd-writer/SKILL.md) | [ZH](skills/zh/ba-brd-writer/SKILL.md) | [JA](skills/ja/ba-brd-writer/SKILL.md) |
| **3. Functional** | **`ba-srs-writer`** | ISO/IEC/IEEE 29148 SRS / FSD (`SYS-xx`), Decision Tables, scheduled Batch/Cron Jobs (`CRON-xx`), RTO/RPO | `validate_srs_doc.py` | [EN](skills/en/ba-srs-writer/SKILL.md) | [VI](skills/vi/ba-srs-writer/SKILL.md) | [ZH](skills/zh/ba-srs-writer/SKILL.md) | [JA](skills/ja/ba-srs-writer/SKILL.md) |
| **3. Functional** | **`ba-usecase-spec`** | PlantUML Use Case Diagram (`<<include>>`, `<<extend>>`) + 13-field `UC-xx` spec (`Trigger` vs `Pre-Condition`, `Alt` vs `Exc`) | `validate_usecase_spec.py` | [EN](skills/en/ba-usecase-spec/SKILL.md) | [VI](skills/vi/ba-usecase-spec/SKILL.md) | [ZH](skills/zh/ba-usecase-spec/SKILL.md) | [JA](skills/ja/ba-usecase-spec/SKILL.md) |
| **3. Functional** | **`ba-uml-state-activity`** | PlantUML State Machines & Swimlane Activity Diagrams + directed-graph dead-end/unreachable state audit | `validate_state_puml.py` | [EN](skills/en/ba-uml-state-activity/SKILL.md) | [VI](skills/vi/ba-uml-state-activity/SKILL.md) | [ZH](skills/zh/ba-uml-state-activity/SKILL.md) | [JA](skills/ja/ba-uml-state-activity/SKILL.md) |
| **3. Functional** | **`ba-user-story`** | Agile Backlog (`US-xx`) with testable `Given/When/Then` BDD Acceptance Criteria and **INVEST** story splitting | `validate_user_stories.py` | [EN](skills/en/ba-user-story/SKILL.md) | [VI](skills/vi/ba-user-story/SKILL.md) | [ZH](skills/zh/ba-user-story/SKILL.md) | [JA](skills/ja/ba-user-story/SKILL.md) |
| **4. Tech Design** | **`ba-screen-ui-spec`** | Screen Spec (`SCR-xx`), ASCII Wireframes, 5 UI States (`Empty/Loading/Success/Error/Read-Only`), Field Validation & Debounce Matrix | `validate_screen_spec.py` | [EN](skills/en/ba-screen-ui-spec/SKILL.md) | [VI](skills/vi/ba-screen-ui-spec/SKILL.md) | [ZH](skills/zh/ba-screen-ui-spec/SKILL.md) | [JA](skills/ja/ba-screen-ui-spec/SKILL.md) |
| **4. Tech Design** | **`ba-wireframe-prototype`** | Single-file offline interactive monochrome HTML Wireframe with live 5-State Switcher (`Empty/Loading/Success/Error/Read-Only`) | `validate_wireframe_html.py` | [EN](skills/en/ba-wireframe-prototype/SKILL.md) | [VI](skills/vi/ba-wireframe-prototype/SKILL.md) | [ZH](skills/zh/ba-wireframe-prototype/SKILL.md) | [JA](skills/ja/ba-wireframe-prototype/SKILL.md) |
| **4. Tech Design** | **`ba-rbac-audit-spec`** | RBAC/ABAC Permission Matrix, 4-Eyes Maker–Checker SoD guard, Multi-Channel Notification Matrix (`EVT-xx`), WORM Audit Log | `validate_rbac_matrix.py` | [EN](skills/en/ba-rbac-audit-spec/SKILL.md) | [VI](skills/vi/ba-rbac-audit-spec/SKILL.md) | [ZH](skills/zh/ba-rbac-audit-spec/SKILL.md) | [JA](skills/ja/ba-rbac-audit-spec/SKILL.md) |
| **4. Tech Design** | **`ba-erd-data-model`** | PlantUML Crow's Foot 3NF ERD + Data Dictionary (`PK/FK`, junction tables, `DECIMAL(19,4)` money, PII encryption, Soft Delete) | `validate_erd_puml.py` | [EN](skills/en/ba-erd-data-model/SKILL.md) | [VI](skills/vi/ba-erd-data-model/SKILL.md) | [ZH](skills/zh/ba-erd-data-model/SKILL.md) | [JA](skills/ja/ba-erd-data-model/SKILL.md) |
| **4. Tech Design** | **`ba-api-integration-spec`** | REST/Webhook Contract (`API-xx`), OpenAPI 3.1 stub, Source-to-Target Mapping, Error Catalog, `Idempotency-Key` & Sequence Diagram | `validate_sequence_puml.py` | [EN](skills/en/ba-api-integration-spec/SKILL.md) | [VI](skills/vi/ba-api-integration-spec/SKILL.md) | [ZH](skills/zh/ba-api-integration-spec/SKILL.md) | [JA](skills/ja/ba-api-integration-spec/SKILL.md) |
| **5. Data & Cutover** | **`ba-sql-analytics-report`** | BA Diagnostic/Reconciliation SQL + BI/Operational Report & KPI Formula Dictionary (`RPT-xx`, `T+0/T+1` cut-off, rounding) | `validate_sql_and_report.py` | [EN](skills/en/ba-sql-analytics-report/SKILL.md) | [VI](skills/vi/ba-sql-analytics-report/SKILL.md) | [ZH](skills/zh/ba-sql-analytics-report/SKILL.md) | [JA](skills/ja/ba-sql-analytics-report/SKILL.md) |
| **5. Data & Cutover** | **`ba-data-migration-cutover`** | Source-to-Target Data Migration Mapping (DMS), Cleansing Rules, `0.00` Variance Reconciliation, Cutover & Rollback Runbook | `validate_migration_plan.py` | [EN](skills/en/ba-data-migration-cutover/SKILL.md) | [VI](skills/vi/ba-data-migration-cutover/SKILL.md) | [ZH](skills/zh/ba-data-migration-cutover/SKILL.md) | [JA](skills/ja/ba-data-migration-cutover/SKILL.md) |
| **6. QA & Audit** | **`ba-spec-reviewer`** | Pre-dev Specification Quality Gate (`Critical/Major/Minor` rubric), cross-artifact traceability check, `PASS/FAIL` verdict | `audit_spec_traceability.py` | [EN](skills/en/ba-spec-reviewer/SKILL.md) | [VI](skills/vi/ba-spec-reviewer/SKILL.md) | [ZH](skills/zh/ba-spec-reviewer/SKILL.md) | [JA](skills/ja/ba-spec-reviewer/SKILL.md) |
| **6. QA & Audit** | **`ba-uat-test-suite`** | UAT Test Plan, 6-category Test Cases (`TC-xx`: Happy/Alt/Negative/Boundary/RBAC/Concurrency), full RTM & Sign-off Pack | `validate_uat_coverage.py` | [EN](skills/en/ba-uat-test-suite/SKILL.md) | [VI](skills/vi/ba-uat-test-suite/SKILL.md) | [ZH](skills/zh/ba-uat-test-suite/SKILL.md) | [JA](skills/ja/ba-uat-test-suite/SKILL.md) |
| **7. Governance** | **`ba-change-request-impact`** | Formal Change Request (`CR-xx`) Before/After diff + 6-Layer Impact Assessment (BR, Scope, UI, DB, API, UAT/Timeline) | `validate_cr_impact.py` | [EN](skills/en/ba-change-request-impact/SKILL.md) | [VI](skills/vi/ba-change-request-impact/SKILL.md) | [ZH](skills/zh/ba-change-request-impact/SKILL.md) | [JA](skills/ja/ba-change-request-impact/SKILL.md) |
| **0. BABOK Plan** | **`ba-planning-governance`** | BABOK Ch 3 & 7.4: Predictive/Adaptive BA Approach, Governance/Approvals, Traceability/Reuse, BA KPIs & Viewpoints | `validate_ba_plan.py` | [EN](skills/en/ba-planning-governance/SKILL.md) | [VI](skills/vi/ba-planning-governance/SKILL.md) | [ZH](skills/zh/ba-planning-governance/SKILL.md) | [JA](skills/ja/ba-planning-governance/SKILL.md) |
| **0. Strategy** | **`ba-strategy-analysis`** | BABOK Ch 2 & 6: BACCM (6 concepts), Current/Future State, BMC, SWOT, 5 Whys/Fishbone, Enterprise Readiness & `TRN-xx` | `validate_strategy_analysis.py` | [EN](skills/en/ba-strategy-analysis/SKILL.md) | [VI](skills/vi/ba-strategy-analysis/SKILL.md) | [ZH](skills/zh/ba-strategy-analysis/SKILL.md) | [JA](skills/ja/ba-strategy-analysis/SKILL.md) |
| **0. Risk & RAID** | **`ba-risk-analysis`** | BABOK 6.3 & 10.38: Quantified Risk Register (`RSK-xx` L×I), Risk Tolerance, 5 BABOK Treatments & `ASM/CON/DEP` log | `validate_risk_register.py` | [EN](skills/en/ba-risk-analysis/SKILL.md) | [VI](skills/vi/ba-risk-analysis/SKILL.md) | [ZH](skills/zh/ba-risk-analysis/SKILL.md) | [JA](skills/ja/ba-risk-analysis/SKILL.md) |
| **2. Value & ROI** | **`ba-business-case-value`** | BABOK 7.5–7.6 & 10.20/10.49: Build vs. Buy Design Options, ROI/NPV/IRR/Payback/TCO & Weighted Vendor RFP Scorecard | `validate_business_case.py` | [EN](skills/en/ba-business-case-value/SKILL.md) | [VI](skills/vi/ba-business-case-value/SKILL.md) | [ZH](skills/zh/ba-business-case-value/SKILL.md) | [JA](skills/ja/ba-business-case-value/SKILL.md) |
| **3. Rules & DMN** | **`ba-decision-rules-model`** | BABOK 10.9/10.17/10.11/10.13: Definitional vs. Behavioural Rules, DMN Decision Tables (Hit Policies), Concept Model & DFD | `validate_decision_rules.py` | [EN](skills/en/ba-decision-rules-model/SKILL.md) | [VI](skills/vi/ba-decision-rules-model/SKILL.md) | [ZH](skills/zh/ba-decision-rules-model/SKILL.md) | [JA](skills/ja/ba-decision-rules-model/SKILL.md) |
| **8. Post-Launch** | **`ba-solution-evaluation`** | BABOK Ch 8 (All 5 Tasks): 4-Dim Balanced Scorecard, `SLIM-xx` vs. `ELIM-xx`, Sunk Cost Discipline & Value Recommendations | `validate_solution_eval.py` | [EN](skills/en/ba-solution-evaluation/SKILL.md) | [VI](skills/vi/ba-solution-evaluation/SKILL.md) | [ZH](skills/zh/ba-solution-evaluation/SKILL.md) | [JA](skills/ja/ba-solution-evaluation/SKILL.md) |
| **4. AI / LLM** | **`ba-ai-agent-requirements`** | AI/LLM/RAG & Agentic Spec (`AI-xx`), Golden Eval Dataset, Faithfulness/Hallucination/Latency/Cost SLOs, Guardrails & HITL | `validate_ai_agent_spec.py` | [EN](skills/en/ba-ai-agent-requirements/SKILL.md) | [VI](skills/vi/ba-ai-agent-requirements/SKILL.md) | [ZH](skills/zh/ba-ai-agent-requirements/SKILL.md) | [JA](skills/ja/ba-ai-agent-requirements/SKILL.md) |
| **4. Privacy & DPIA** | **`ba-compliance-privacy-spec`** | PII Inventory (`PII-xx`), GDPR/PDPA/Decree 13/APPI/PIPL Lawful Basis & Consent, Retention/DSAR Erasure SLA & DPIA | `validate_privacy_compliance.py` | [EN](skills/en/ba-compliance-privacy-spec/SKILL.md) | [VI](skills/vi/ba-compliance-privacy-spec/SKILL.md) | [ZH](skills/zh/ba-compliance-privacy-spec/SKILL.md) | [JA](skills/ja/ba-compliance-privacy-spec/SKILL.md) |
| **4. Async Events** | **`ba-event-architecture-spec`** | Event-Driven Architecture (`DE-xx`), Kafka/PubSub Topic & Partition Key, AsyncAPI Schema, Transactional Outbox, DLQ & UX | `validate_event_spec.py` | [EN](skills/en/ba-event-architecture-spec/SKILL.md) | [VI](skills/vi/ba-event-architecture-spec/SKILL.md) | [ZH](skills/zh/ba-event-architecture-spec/SKILL.md) | [JA](skills/ja/ba-event-architecture-spec/SKILL.md) |
| **7. Go-Live ORR** | **`ba-release-readiness-training`** | Operational Readiness (`ORR-xx`), Canary/Feature Flag Kill-Switch, Role-Based SOP & Training, Hypercare L1/L2/L3 SLA | `validate_release_readiness.py` | [EN](skills/en/ba-release-readiness-training/SKILL.md) | [VI](skills/vi/ba-release-readiness-training/SKILL.md) | [ZH](skills/zh/ba-release-readiness-training/SKILL.md) | [JA](skills/ja/ba-release-readiness-training/SKILL.md) |

---

## Industry Coverage (10 Domains)

Built-in domain playbooks in [`data/domains.csv`](data/domains.csv) ground stakeholders, OOA objects, channel splits, and compliance controls across 10 enterprise verticals:

| Sector | Covered Domains | Key Built-in Controls |
| :--- | :--- | :--- |
| **Finance, Banking & Insurance** | Digital Banking eKYC, E-Wallet & Payments, Digital Lending & BNPL, InsurTech Policy & Claims | Liveness, Maker–Checker 4-eyes SoD, atomic double-entry ledger, `DECIMAL(19,4)`, Idempotency Key, IFRS9/Basel logging |
| **Enterprise & Modernization** | B2B HRM / CRM / ERP SaaS, Core System Modernization & Data Migration | Multi-tenant isolation, RBAC/ABAC matrix, Soft Delete, `0.00` variance ETL reconciliation, timed Cutover Rollback |
| **Healthcare** | Clinic Booking & EHR | Receptionist vs. Doctor privacy split, 5–10 min concurrent slot locking |
| **Commerce, Logistics & EdTech** | E-Commerce Fulfillment, Logistics & Fleet, EdTech LMS | Inventory TTL reservation, atomic voucher claim, offline-first POD sync, exam auto-submit |

---

## System Architecture

```mermaid
flowchart TD
    subgraph KB["1. STRUCTURED KNOWLEDGE BASE (9 CSVs — 264 Rules)"]
        D1["domains (10) · nfr-benchmarks (22) · anti-patterns (32) · glossary (56) · checklist (30)"]
        D2["babok-tasks (30) · babok-techniques (50) · babok-competencies (29) · babok-perspectives (5)"]
    end

    subgraph Engine["2. OFFLINE REASONING ENGINE (scripts/)"]
        Search["search.py (BM25 EN/VI/ZH/JA Multilingual)"]
        Blue["ba_blueprint.py (Perspective + BACCM + MASTER.md Generator)"]
    end

    subgraph Pipeline["3. 27-SKILL 5-COMPONENT MULTILINGUAL SUITE (en / vi / zh / ja — 108 Packages)"]
        P1["0-2. Strategy, Plan & Analysis: plan · strategy · risk · stakeholder · elicitation · mom · gap-ooa · bpmn · brd · business-case"]
        P2["3. Functional & Rules: srs · usecase · uml-state-activity · user-story · decision-rules"]
        P3["4. Tech Design: screen-ui · wireframe · rbac-audit · erd-data-model · api-integration"]
        P4["5-8. Data, UAT, CR & Eval: sql-report · migration-cutover · spec-reviewer · uat · cr-impact · solution-evaluation"]
    end

    subgraph Auditors["4. DETERMINISTIC VALIDATORS & CI"]
        V1["validate_skills.py (5-Component Anatomy & EN/VI/ZH/JA Parity)"]
        V2["validate_data.py (RFC-4180 CSV Integrity)"]
        V3["State · ERD · Sequence · Draw.io XML · End-to-End RTM Auditors"]
    end

    D1 & D2 --> Search --> Blue
    Search -.-> P1 & P2 & P3 & P4
    P1 --> P2 --> P3 --> P4
    P2 & P3 & P4 --> V3
    P1 & P2 & P3 & P4 --> V1
    D1 & D2 --> V2
```

---

## Multi-Platform Installation

### Requirements
- `bash` (macOS / Linux / Git Bash) or PowerShell 5.1+ / 7+ (Windows `scripts/install.ps1`)
- Python 3.9+ (standard library only — zero external packages required)

### Install in One Command (`npx` / Linux / macOS / Windows)

```bash
# NPX zero-clone one-command install (macOS / Linux / Windows — Node.js 18+)
npx github:Faewon/itba-agent-skills --lang en --target antigravity --global
# Or after npm publish:
npx itba-agent-skills --lang en --target claude --global

# Zero-clone one-line install (macOS / Linux — curl + bash)
curl -fsSL https://raw.githubusercontent.com/Faewon/itba-agent-skills/main/scripts/bootstrap.sh | bash -s -- --lang en --target antigravity --global

# Zero-clone one-line install (Windows PowerShell)
& ([scriptblock]::Create((irm https://raw.githubusercontent.com/Faewon/itba-agent-skills/main/scripts/bootstrap.ps1))) -Lang en -Target antigravity -Global

# Or clone and install all 31 5-component skills globally (--lang en|vi|zh|ja)
git clone https://github.com/Faewon/itba-agent-skills.git
cd itba-agent-skills

./scripts/install.sh --lang en --target antigravity --global
./scripts/install.sh --lang zh --target antigravity --global
./scripts/install.sh --lang ja --target antigravity --global

# Install only selected skills into a project workspace
./scripts/install.sh --lang vi --target claude --skill ba-brd-writer,ba-erd-data-model --workspace /path/to/project

# Windows PowerShell: install globally or selectively into a workspace
.\scripts\install.ps1 -Lang vi -Target cursor -Global
.\scripts\install.ps1 -Lang en -Target claude -Skill ba-srs-writer,ba-api-integration-spec -Workspace C:\Projects\MyApp
```

| `--target` | Global Path (`--global`) | Workspace Path (`--workspace <dir>`) |
| :--- | :--- | :--- |
| `antigravity` *(default)* | `~/.gemini/config/skills/` | `<dir>/.agents/skills/` |
| `claude` | `~/.claude/skills/` | `<dir>/.claude/skills/` |
| `cursor` | `~/.cursor/skills/` | `<dir>/.cursor/skills/` |
| `copilot` | `~/.copilot/skills/` | `<dir>/.github/skills/` |
| `codex` | `~/.codex/skills/` | `<dir>/.codex/skills/` |
| `windsurf` | `~/.codeium/windsurf/skills/` | `<dir>/.windsurf/skills/` |
| `all` | Installs into all 6 global locations | Installs into all 6 workspace locations |

---

## Offline Word (`.docx`) & Excel (`.xlsx`) Export

Use the unified offline CLI (`scripts/itba.py`, or `pip install -e .` for `itba` / `itba-mcp`) to export any specification directory into Word, Excel, Jira/ADO/Linear/GitHub Issues, Confluence/Notion wikis, Bi-Directional RTM, a single-file offline HTML Spec Portal (with Quality Gate badges & `--diff-base`), or a 0–100 Spec Quality Scorecard (zero external packages):

```bash
python3 scripts/itba.py office --docx examples/ekyc-onboarding/ -o ./out/ekyc-spec.docx
python3 scripts/itba.py office --xlsx examples/ekyc-onboarding/ -o ./out/ekyc-tables.xlsx
python3 scripts/itba.py backlog examples/ekyc-onboarding/ --format linear -o ./out/linear-backlog.csv
python3 scripts/itba.py backlog examples/ekyc-onboarding/ --format github -o ./out/github-issues.json
python3 scripts/itba.py wiki examples/ai-support-copilot/ --format confluence -o ./out/confluence/
python3 scripts/itba.py wiki examples/ai-support-copilot/ --format notion -o ./out/notion/
python3 scripts/itba.py rtm examples/ekyc-onboarding/ --md ./out/rtm.md --csv ./out/rtm.csv --html ./out/rtm.html
python3 scripts/itba.py portal examples/ai-support-copilot/ -o ./out/ai-portal.html --title "AI Copilot Portal"
python3 scripts/itba.py score examples/ai-support-copilot/ --min-score 85
```

### Local MCP Server v1.1 (Claude Desktop / Cursor / Windsurf / Antigravity)
Expose all 9 CSV datasets, Blueprint Generator, 31 validators, Spec Quality Scorecard, RTM/Backlog exporters (8 tools), 4 guided workflow prompts, and on-demand `itba://skills/{lang}/{skill_name}` resources natively over JSON-RPC stdio — see [mcp/README.md](mcp/README.md):

```bash
python3 mcp/itba_mcp_server.py --self-test
```

---

## Verified End-to-End Showcases (EN / VI / ZH / JA — 5 Suites)

- **English Enterprise AI / Privacy / Event / ORR Showcase — [`examples/ai-support-copilot/`](examples/ai-support-copilot/):** 8 verified artifacts (**100/100 Grade A**) covering `ai-agent-spec.md`, `privacy-compliance.md`, `event-architecture.md`, `release-readiness.md`, `brd.md`, `use-cases.md`, `erd.puml`, `lifecycle.puml`.
- **English FinTech Showcase — [`examples/ekyc-onboarding/`](examples/ekyc-onboarding/):** 11 verified artifacts (`brd.md`, `srs.md`, `use-cases.md`, `uat-cases.md`, `lifecycle.puml`, `erd.puml`, `api-sequence.puml`, `process.drawio`, `strategy-analysis.md`, `business-case.md`, `solution-evaluation.md`).
- **Vietnamese Healthcare Showcase — [`examples/dat-lich-phong-kham/`](examples/dat-lich-phong-kham/):** 8 verified artifacts (`brd.md`, `use-cases.md`, `erd.puml`, `lifecycle.puml`, `uat-cases.md`, `strategy-analysis.md`, `business-case.md`, `solution-evaluation.md`).
- **Chinese E-Commerce Showcase — [`examples/zh-ecommerce-order/`](examples/zh-ecommerce-order/):** 6 verified artifacts (`brd.md`, `strategy-analysis.md`, `use-cases.md`, `uat-cases.md`, `erd.puml`, `lifecycle.puml`).
- **Japanese B2B SaaS Showcase — [`examples/ja-expense-approval/`](examples/ja-expense-approval/):** 6 verified artifacts (`brd.md`, `strategy-analysis.md`, `use-cases.md`, `uat-cases.md`, `erd.puml`, `lifecycle.puml`).

---

## Validation & CI

Run the full verification suite from the repository root:

```bash
python3 scripts/itba.py doctor
for d in examples/*/; do python3 scripts/score_spec_suite.py "$d" --min-score 85; done
python3 -m unittest discover -s tests -v
```

GitHub Actions executes 5-component skill validation, CSV validation, showcase audits, and all unit tests automatically on every `push` and `pull_request` via [`.github/workflows/skills-checks.yml`](.github/workflows/skills-checks.yml).

---

## License

MIT License — see [LICENSE](LICENSE).
