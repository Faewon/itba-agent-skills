<div align="center">

<img src="assets/banner.png" alt="ITBA Agent Skills Banner" width="100%"/>

# ITBA Agent Skills

**Complete 19-Skill Bilingual (EN / VI) 5-Component Agent Skills Suite & Offline Knowledge Engine for IT Business Analysts & System Analysts**

*Turn raw stakeholder briefs into traceable BRDs, IEEE 29148 SRS, BPMN 2.0 Draw.io XML, Crow's Foot ERDs, OpenAPI & Sequence contracts, RBAC/SoD matrices, SQL reconciliation specs, UAT suites, and 6-layer Change Requests across 6 AI coding platforms.*

<br/>

<p align="center">
  <a href="https://agentskills.io"><img src="https://img.shields.io/badge/Standard-agentskills.io%20(5--Component)-0284C7.svg?style=for-the-badge" alt="agentskills.io Standard"/></a>
  <a href="#skill-catalog-19-skills-x-en--vi--38-packages"><img src="https://img.shields.io/badge/Skills-19%20x%20EN%2FVI%20(38%20Packages)-059669.svg?style=for-the-badge" alt="19 Bilingual Skills"/></a>
  <a href="#offline-knowledge-engine--blueprint-preview"><img src="https://img.shields.io/badge/Knowledge_Base-96%20Structured%20Rules-111827.svg?style=for-the-badge" alt="96 Structured Rules"/></a>
  <a href=".github/workflows/skills-checks.yml"><img src="https://img.shields.io/badge/CI-GitHub%20Actions-475569.svg?style=for-the-badge&logo=githubactions&logoColor=white" alt="GitHub Actions CI"/></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-059669.svg?style=for-the-badge" alt="MIT License"/></a>
</p>

**Language:** **English** | [Tiếng Việt](README.vi.md)

[Blueprint Preview](#offline-knowledge-engine--blueprint-preview) •
[Skill Anatomy](#complete-5-component-skill-anatomy) •
[Skill Catalog (19)](#skill-catalog-19-skills-x-en--vi--38-packages) •
[Industry Coverage](#industry-coverage-10-domains) •
[Architecture](#system-architecture) •
[Installation](#multi-platform-installation) •
[Testing & CI](#validation--ci) •
[Docs Index](docs/README.md)

</div>

---

> [!IMPORTANT]
> **WHY ITBA AGENT SKILLS?**
>
> Ad-hoc AI prompts fail on real enterprise IT Business Analysis & System Analysis: every new chat forgets your 10-column `Stakeholder Register`, blurs undecided proposals into confirmed decisions, writes unmeasurable NFRs (*"fast, secure"*), uses `FLOAT` on monetary columns, allows Maker = Checker self-approval in RBAC, or hallucinates policies instead of flagging `[TO BE CONFIRMED]`.
>
> **ITBA Agent Skills v1.5** packages **19 self-contained 5-component skills** (in both English and Vietnamese — **38 portable packages**), a **5-table CSV Knowledge Base (96 verified rules across 10 domains)** with an **offline BM25 search & blueprint engine**, and **deterministic Python validators** across the entire 7-phase SDLC.

---

## Complete 5-Component Skill Anatomy

Every single skill package in `skills/en/<skill-name>/` and `skills/vi/<skill-name>/` follows the complete 5-component layout so it runs standalone anywhere without broken relative links:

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
python3 scripts/ba_blueprint.py "online eKYC banking onboarding" --project "Digital Bank eKYC" --persist ./ba-spec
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

## Skill Catalog (19 Skills x EN / VI = 38 Packages)

Both `skills/en/` and `skills/vi/` ship **19 5-component skills (38 packages)** locked in 100% CI-enforced parity:

| SDLC Phase | Skill | Core Deliverable & Guardrails | Embedded Validator (`scripts/`) | EN | VI |
| :---: | :--- | :--- | :--- | :---: | :---: |
| **1. Discovery** | **`ba-stakeholder-scope`** | 4-quadrant Power–Interest Matrix, 10-col `Stakeholder Register` (`Strategy Owner = delivery team`), App vs. Ops scope | `validate_stakeholder_register.py` | [EN](skills/en/ba-stakeholder-scope/SKILL.md) | [VI](skills/vi/ba-stakeholder-scope/SKILL.md) |
| **1. Discovery** | **`ba-elicitation-plan`** | Pre-interview BABOK technique plan, document analysis gaps, role-segmented open probing question bank (`Q-xx`) | `validate_elicitation_plan.py` | [EN](skills/en/ba-elicitation-plan/SKILL.md) | [VI](skills/vi/ba-elicitation-plan/SKILL.md) |
| **1. Discovery** | **`ba-meeting-minutes`** | Elicitation MoM separating `DEC-xx`, owner+deadline Action Items, `[TO BE CONFIRMED]` `OQ-xx`, and client confirmation email | `validate_mom.py` | [EN](skills/en/ba-meeting-minutes/SKILL.md) | [VI](skills/vi/ba-meeting-minutes/SKILL.md) |
| **2. Analysis** | **`ba-gap-ooa`** | 5-dimension As-Is/To-Be GAP Analysis + 5-step OOA separating external `Actors` from persistent `Objects` | `validate_gap_ooa.py` | [EN](skills/en/ba-gap-ooa/SKILL.md) | [VI](skills/vi/ba-gap-ooa/SKILL.md) |
| **2. Analysis** | **`ba-bpmn-architect`** | BPMN 2.0 (White-box vs. Black-box Pools, Sequence vs. Message Flows, Transactions) → editable `.drawio` XML | `validate_drawio_xml.py` | [EN](skills/en/ba-bpmn-architect/SKILL.md) | [VI](skills/vi/ba-bpmn-architect/SKILL.md) |
| **2. Analysis** | **`ba-brd-writer`** | Traceable BRDs (`OBJ/BR/FR/NFR`), MoSCoW (`Must <= 70%`), quantified NFRs, and Security/PII pushback gates | `validate_brd.py` | [EN](skills/en/ba-brd-writer/SKILL.md) | [VI](skills/vi/ba-brd-writer/SKILL.md) |
| **3. Functional** | **`ba-srs-writer`** | ISO/IEC/IEEE 29148 SRS / FSD (`SYS-xx`), Decision Tables, scheduled Batch/Cron Jobs (`CRON-xx`), RTO/RPO | `validate_srs_doc.py` | [EN](skills/en/ba-srs-writer/SKILL.md) | [VI](skills/vi/ba-srs-writer/SKILL.md) |
| **3. Functional** | **`ba-usecase-spec`** | PlantUML Use Case Diagram (`<<include>>`, `<<extend>>`) + 13-field `UC-xx` spec (`Trigger` vs `Pre-Condition`, `Alt` vs `Exc`) | `validate_usecase_spec.py` | [EN](skills/en/ba-usecase-spec/SKILL.md) | [VI](skills/vi/ba-usecase-spec/SKILL.md) |
| **3. Functional** | **`ba-uml-state-activity`** | PlantUML State Machines & Swimlane Activity Diagrams + directed-graph dead-end/unreachable state audit | `validate_state_puml.py` | [EN](skills/en/ba-uml-state-activity/SKILL.md) | [VI](skills/vi/ba-uml-state-activity/SKILL.md) |
| **3. Functional** | **`ba-user-story`** | Agile Backlog (`US-xx`) with testable `Given/When/Then` BDD Acceptance Criteria and **INVEST** story splitting | `validate_user_stories.py` | [EN](skills/en/ba-user-story/SKILL.md) | [VI](skills/vi/ba-user-story/SKILL.md) |
| **4. Tech Design** | **`ba-screen-ui-spec`** | Screen Spec (`SCR-xx`), ASCII Wireframes, 5 UI States (`Empty/Loading/Success/Error/Read-Only`), Field Validation & Debounce Matrix | `validate_screen_spec.py` | [EN](skills/en/ba-screen-ui-spec/SKILL.md) | [VI](skills/vi/ba-screen-ui-spec/SKILL.md) |
| **4. Tech Design** | **`ba-rbac-audit-spec`** | RBAC/ABAC Permission Matrix, 4-Eyes Maker–Checker SoD guard, Multi-Channel Notification Matrix (`EVT-xx`), WORM Audit Log | `validate_rbac_matrix.py` | [EN](skills/en/ba-rbac-audit-spec/SKILL.md) | [VI](skills/vi/ba-rbac-audit-spec/SKILL.md) |
| **4. Tech Design** | **`ba-erd-data-model`** | PlantUML Crow's Foot 3NF ERD + Data Dictionary (`PK/FK`, junction tables, `DECIMAL(19,4)` money, PII encryption, Soft Delete) | `validate_erd_puml.py` | [EN](skills/en/ba-erd-data-model/SKILL.md) | [VI](skills/vi/ba-erd-data-model/SKILL.md) |
| **4. Tech Design** | **`ba-api-integration-spec`** | REST/Webhook Contract (`API-xx`), OpenAPI 3.1 stub, Source-to-Target Mapping, Error Catalog, `Idempotency-Key` & Sequence Diagram | `validate_sequence_puml.py` | [EN](skills/en/ba-api-integration-spec/SKILL.md) | [VI](skills/vi/ba-api-integration-spec/SKILL.md) |
| **5. Data & Cutover** | **`ba-sql-analytics-report`** | BA Diagnostic/Reconciliation SQL + BI/Operational Report & KPI Formula Dictionary (`RPT-xx`, `T+0/T+1` cut-off, rounding) | `validate_sql_and_report.py` | [EN](skills/en/ba-sql-analytics-report/SKILL.md) | [VI](skills/vi/ba-sql-analytics-report/SKILL.md) |
| **5. Data & Cutover** | **`ba-data-migration-cutover`** | Source-to-Target Data Migration Mapping (DMS), Cleansing Rules, `0.00` Variance Reconciliation, Cutover & Rollback Runbook | `validate_migration_plan.py` | [EN](skills/en/ba-data-migration-cutover/SKILL.md) | [VI](skills/vi/ba-data-migration-cutover/SKILL.md) |
| **6. QA & Audit** | **`ba-spec-reviewer`** | Pre-dev Specification Quality Gate (`Critical/Major/Minor` rubric), cross-artifact traceability check, `PASS/FAIL` verdict | `audit_spec_traceability.py` | [EN](skills/en/ba-spec-reviewer/SKILL.md) | [VI](skills/vi/ba-spec-reviewer/SKILL.md) |
| **6. QA & Audit** | **`ba-uat-test-suite`** | UAT Test Plan, 6-category Test Cases (`TC-xx`: Happy/Alt/Negative/Boundary/RBAC/Concurrency), full RTM & Sign-off Pack | `validate_uat_coverage.py` | [EN](skills/en/ba-uat-test-suite/SKILL.md) | [VI](skills/vi/ba-uat-test-suite/SKILL.md) |
| **7. Governance** | **`ba-change-request-impact`** | Formal Change Request (`CR-xx`) Before/After diff + 6-Layer Impact Assessment (BR, Scope, UI, DB, API, UAT/Timeline) | `validate_cr_impact.py` | [EN](skills/en/ba-change-request-impact/SKILL.md) | [VI](skills/vi/ba-change-request-impact/SKILL.md) |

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
    subgraph KB["1. STRUCTURED KNOWLEDGE BASE (data/*.csv — 96 Rules)"]
        D1["domains.csv (10) · nfr-benchmarks.csv (16)"]
        D2["ba-anti-patterns.csv (24) · glossary-itba.csv (26) · review-checklist.csv (20)"]
    end

    subgraph Engine["2. OFFLINE REASONING ENGINE (scripts/)"]
        Search["search.py (BM25 EN/VI Diacritic-Insensitive)"]
        Blue["ba_blueprint.py (ASCII + MASTER.md Generator)"]
    end

    subgraph Pipeline["3. 19-SKILL 5-COMPONENT BILINGUAL SUITE (skills/en & skills/vi — 38 Packages)"]
        P1["1-2. Discovery & Analysis: stakeholder · elicitation · mom · gap-ooa · bpmn · brd"]
        P2["3. Functional Spec: srs · usecase · uml-state-activity · user-story"]
        P3["4. Tech Design: screen-ui · rbac-audit · erd-data-model · api-integration"]
        P4["5-7. Data, UAT & CR: sql-report · migration-cutover · spec-reviewer · uat · cr-impact"]
    end

    subgraph Auditors["4. DETERMINISTIC VALIDATORS & CI"]
        V1["validate_skills.py (5-Component Anatomy & EN<->VI Parity)"]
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

### Install in One Command (Linux / macOS & Windows)

```bash
git clone https://github.com/Faewon/itba-agent-skills.git
cd itba-agent-skills

# macOS / Linux: install all 19 English 5-component skills globally for Antigravity
./scripts/install.sh --lang en --target antigravity --global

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

## Verified End-to-End Showcase

Explore [`examples/ekyc-onboarding/`](examples/ekyc-onboarding/) for a complete 8-artifact verified package (`brd.md`, `srs.md`, `use-cases.md`, `uat-cases.md`, `lifecycle.puml`, `erd.puml`, `api-sequence.puml`, `process.drawio`) audited across full `OBJ -> BR -> FR -> SYS -> UC/US -> TC` traceability in CI.

---

## Validation & CI

Run the full verification suite from the repository root:

```bash
python3 scripts/validate_skills.py
python3 scripts/validate_data.py
python3 scripts/validate_triggers.py
python3 scripts/validate_state_puml.py examples/ekyc-onboarding/lifecycle.puml
python3 scripts/validate_erd_puml.py examples/ekyc-onboarding/erd.puml
python3 scripts/validate_sequence_puml.py examples/ekyc-onboarding/api-sequence.puml
python3 scripts/validate_drawio_xml.py examples/ekyc-onboarding/process.drawio
python3 scripts/audit_spec_traceability.py examples/ekyc-onboarding/ --require-tc
python3 -m unittest discover -s tests -v
```

GitHub Actions executes 5-component skill validation, CSV validation, showcase audits, and all unit tests automatically on every `push` and `pull_request` via [`.github/workflows/skills-checks.yml`](.github/workflows/skills-checks.yml).

---

## License

MIT License — see [LICENSE](LICENSE).
