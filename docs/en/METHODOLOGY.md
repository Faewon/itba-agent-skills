# ITBA Methodology, 5-Component Skill Standard & Quality Gates

Internal specification governing all **31 BABOK v3 + Modern Enterprise skills across 4 languages (EN / VI / ZH / JA — 124 self-contained skill packages)** in `itba-agent-skills` so every artifact across discovery, analysis, modeling, technical system design, data/migration, UAT, and change governance supports **bi-directional traceability** and deterministic auditing.

---

## 1. The 5-Component Self-Contained Skill Standard

Every skill directory in `skills/en/`, `skills/vi/`, `skills/zh/`, and `skills/ja/` ships all five components so it operates identically inside this repository or installed standalone in `~/.claude/skills/`, `~/.cursor/skills/`, or `~/.gemini/config/skills/`:

1. **`SKILL.md` (`<= 500` lines):** `agentskills.io` YAML frontmatter (`name`, `description`, `license`, `compatibility`, `metadata`) + Negative Routing + Input Discovery Gate + Imperative Workflow + Anti-Patterns.
2. **`scripts/`:** Zero-dependency Python 3 validators supporting `--help` and returning deterministic `0`/`1` exit codes.
3. **`references/` (1-level deep):** Domain rules, checklists, notation standards, and worked examples loaded on-demand.
4. **`assets/`:** Static files, JSON schemas, regex/style presets, and domain configuration catalogs.
5. **`templates/`:** Clean boilerplate & output templates (`.md`, `.drawio`, `.puml`, `.yaml`, `.sql`) populated directly during execution.

---

## 2. Standard ID Conventions (End-to-End RTM)

| Prefix | Artifact / Element | Example | Primary Skill |
| :---: | :--- | :---: | :--- |
| `Q-xx` | Role-Tailored Elicitation Question | `Q-01` | `ba-elicitation-plan` |
| `DEC-xx` | Confirmed Meeting Decision | `DEC-01` | `ba-meeting-minutes` |
| `OQ-xx` | Open Question / Pending Confirmation | `OQ-01` | All skills |
| `GAP-xx` | Current-to-Future State Gap | `GAP-01` | `ba-gap-ooa` |
| `OBJ-xx` | Business Objective | `OBJ-01` | `ba-brd-writer` |
| `BR-xx` | Business / Compliance Rule | `BR-01` | `ba-brd-writer` |
| `FR-xx` | Functional Requirement | `FR-01` | `ba-brd-writer` |
| `NFR-xx` | Quantified Non-Functional Requirement | `NFR-01` | `ba-brd-writer` |
| `SYS-xx` | System Functional Module Spec | `SYS-01` | `ba-srs-writer` |
| `CRON-xx` | Scheduled Batch / Cron Job | `CRON-01` | `ba-srs-writer` |
| `UC-xx` | Use Case Specification | `UC-01` | `ba-usecase-spec` |
| `US-xx` | Agile User Story | `US-01` | `ba-user-story` |
| `SCR-xx` | UI Screen Specification | `SCR-01` | `ba-screen-ui-spec` |
| `EVT-xx` | Multi-Channel Notification Event | `EVT-01` | `ba-rbac-audit-spec` |
| `API-xx` | Integration / REST Endpoint Contract | `API-01` | `ba-api-integration-spec` |
| `RPT-xx` / `KPI-xx` | Operational / BI Report & Metric Formula | `RPT-01` | `ba-sql-analytics-report` |
| `TC-xx` | UAT Test Case | `TC-01` | `ba-uat-test-suite` |
| `CR-xx` | Post-Baseline Change Request | `CR-01` | `ba-change-request-impact` |
| `REV-xx` | Specification Audit Rule | `REV-01` | `ba-spec-reviewer` |

---

## 3. Lifecycle Quality Gates

1. **Gate 1 (Discovery & Elicitation):** Stakeholders mapped on the 10-column Register (`Strategy Owner` = delivery team only); open questions isolated as `OQ-xx`, never mixed into `DEC-xx`.
2. **Gate 2 (Business Analysis & BPMN):** `FR-xx` split by channel (`App` vs. `Ops Portal`) with MoSCoW (`Must <= 70%`); `NFR-xx` quantified; OOA separates external `Actors` from persistent `Objects`; `.drawio` BPMN passes `validate_drawio_xml.py`.
3. **Gate 3 (Functional & Behavioral Spec):** SRS links `FR-xx -> SYS-xx` and defines `CRON-xx` locks/retries; State Diagrams pass `validate_state_puml.py` with zero dead-end/unreachable states; `UC-xx` separates `Trigger` vs. `Pre-Condition` and `Alternative` vs. `Exception`.
4. **Gate 4 (Technical System Design):** Screens (`SCR-xx`) specify 5 UI states + Field Validation Matrix; RBAC enforces Maker–Checker SoD (`Maker != Checker`); ERD passes `validate_erd_puml.py` (3NF junction tables, `DECIMAL(19,4)` money); API Sequence passes `validate_sequence_puml.py` with `Idempotency-Key`.
5. **Gate 5 (Data, Migration & BI):** Diagnostic/Report SQL avoids unbounded `SELECT *` and defines `T+0`/`T+1` cut-off; Migration enforces `0.00` financial reconciliation variance and a timed Rollback runbook.
6. **Gate 6 (Audit, UAT & Change Control):** `audit_spec_traceability.py --require-tc` verifies `100% FR-xx -> UC/US -> TC-xx` coverage with `0` unresolved `[TO BE CONFIRMED]` markers; post-sign-off changes require formal `CR-xx` 6-layer impact analysis.

---

## 4. Anti-Hallucination Rule
- Whenever factual inputs are missing (names, deadlines, thresholds, SLAs, fee formulas), **explicitly mark `[TO BE CONFIRMED]`** rather than inventing numbers or policies.


---

## 5. Full BABOK® Guide v3 Alignment (100% Coverage)
- **BACCM™ (6 Core Concepts):** Change, Need, Solution, Stakeholder, Value, Context.
- **4-Tier Requirements Classification Schema:** Business (`OBJ-xx`), Stakeholder (`STK-xx`), Solution (`FR-xx` / `NFR-xx`), and Transition (`TRN-xx`).
- **7.2 Verification vs. 7.3 Validation:** Verification checks all 9 quality characteristics (Atomic, Complete, Consistent, Concise, Feasible, Unambiguous, Testable, Prioritized, Understandable); Validation confirms business value alignment.
- **Complete 30 Tasks / 29 Competencies / 50 Techniques / 5 Perspectives Mapping:** See [BABOK-V3-COVERAGE-MATRIX.md](BABOK-V3-COVERAGE-MATRIX.md).
