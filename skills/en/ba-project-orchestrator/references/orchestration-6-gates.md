# 6-Gate ITBA Orchestration Tracks & Gate Exit Criteria

## 1. Choosing the Right Delivery Track

| Track | When to Choose | Mandatory Skill Sequence |
| :--- | :--- | :--- |
| **Track A — Greenfield Product / Feature** | New digital banking app, SaaS module, or booking platform from scratch | `ba-stakeholder-scope` → `ba-elicitation-plan` → `ba-brd-writer` → `ba-bpmn-architect` → `ba-srs-writer` → `ba-usecase-spec` → `ba-uml-state-activity` → `ba-screen-ui-spec` → `ba-wireframe-prototype` → `ba-rbac-audit-spec` → `ba-erd-data-model` → `ba-api-integration-spec` → `ba-spec-reviewer` → `ba-uat-test-suite` |
| **Track B — Legacy Core Migration & Cutover** | Replacing legacy core DB, ERP, or ledger with zero-variance balance transfer | `ba-stakeholder-scope` → `ba-gap-ooa` → `ba-erd-data-model` → `ba-data-migration-cutover` → `ba-sql-analytics-report` → `ba-uat-test-suite` → `ba-spec-reviewer` |
| **Track C — Post-Baseline Change Request** | Modifying requirements after `v1.0` sign-off | `ba-change-request-impact` → update affected baseline specs (`ba-brd-writer` / `ba-srs-writer` / `ba-erd-data-model` / `ba-api-integration-spec` / `ba-uat-test-suite`) → `ba-spec-reviewer` |

---

## 2. Hard Gate Exit Criteria

- **Gate 1 Exit:** 10-column Stakeholder Register valid (`Strategy Owner` = delivery team), In/Out Scope split App vs. Ops Portal.
- **Gate 2 Exit:** `BRD` has `OBJ/BR/FR/NFR`, `Must <= 70%`, quantified NFRs, Security pushback logged, `.drawio` BPMN valid.
- **Gate 3 Exit:** `SRS` maps `FR -> SYS` & defines `CRON-xx`; State Diagram passes `validate_state_puml.py`; `UC-xx` / `US-xx` cover 100% `Must` `FR-xx`.
- **Gate 4 Exit:** `SCR-xx` covers 5 UI states (+ optional interactive HTML wireframe); RBAC has 0 Maker–Checker SoD conflicts; ERD passes `validate_erd_puml.py`; API Sequence passes `validate_sequence_puml.py`.
- **Gate 5 Exit:** SQL queries pass linter; Migration plan mandates `0.00` financial variance & timed Rollback.
- **Gate 6 Exit:** `ba-spec-reviewer` issues `PASS` (`0 Critical`); UAT covers 100% `FR-xx -> TC-xx`; `0` unresolved `[TO BE CONFIRMED]` markers.

---

## 3. BABOK v3 Perspectives & Extended Tracks (Gate 0 & Gate 7)

| BABOK v3 Perspective | Recommended Skill Pipeline Focus |
| :--- | :--- |
| **11.1 Agile** | `ba-strategy-analysis` -> `ba-stakeholder-scope` -> `ba-user-story` -> `ba-screen-ui-spec` -> `ba-wireframe-prototype` -> `ba-api-integration-spec` -> `ba-uat-test-suite` -> `ba-solution-evaluation` |
| **11.2 Business Intelligence (BI)** | `ba-planning-governance` -> `ba-stakeholder-scope` -> `ba-strategy-analysis` -> `ba-erd-data-model` -> `ba-sql-analytics-report` -> `ba-data-migration-cutover` -> `ba-solution-evaluation` |
| **11.3 Information Technology (IT)** | `ba-planning-governance` -> `ba-strategy-analysis` -> `ba-stakeholder-scope` -> `ba-brd-writer` -> `ba-srs-writer` -> `ba-usecase-spec` -> `ba-screen-ui-spec` -> `ba-rbac-audit-spec` -> `ba-erd-data-model` -> `ba-api-integration-spec` -> `ba-spec-reviewer` -> `ba-uat-test-suite` -> `ba-solution-evaluation` |
| **11.4 Business Architecture** | `ba-strategy-analysis` -> `ba-planning-governance` -> `ba-risk-analysis` -> `ba-business-case-value` -> `ba-decision-rules-model` -> `ba-gap-ooa` -> `ba-solution-evaluation` |
| **11.5 BPM** | `ba-strategy-analysis` -> `ba-stakeholder-scope` -> `ba-gap-ooa` -> `ba-bpmn-architect` -> `ba-decision-rules-model` -> `ba-brd-writer` -> `ba-rbac-audit-spec` -> `ba-solution-evaluation` |

- **Gate 0 (Planning & Strategy — Optional Track D):** `ba-planning-governance` -> `ba-strategy-analysis` -> `ba-risk-analysis` -> `ba-business-case-value` (BACCM, SWOT, ROI/NPV/TCO, `TRN-xx` Transition Requirements).
- **Gate 7 (Post-Launch Solution Evaluation — Optional Track E):** `ba-solution-evaluation` (Balanced Scorecard 4 dimensions, `SLIM-xx` vs. `ELIM-xx`, Sunk Cost & Value-Increase Recommendations).
