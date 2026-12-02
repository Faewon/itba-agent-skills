# BABOK® Guide v3 — 100% Complete Coverage Matrix

> **Coverage Status:** 100% of BABOK® Guide v3 mapped across **27 Multilingual 5-Component Skills** (`EN / VI / ZH / JA = 108 total packages`), **9 Structured RFC-4180 CSV Knowledge Datasets (264 rows)**, and **5 Perspective Modes**.

---

## 1. Chapter 2: Business Analysis Key Concepts
- **2.1 BACCM™ (6 Core Concepts):** `Change`, `Need`, `Solution`, `Stakeholder`, `Value`, `Context` → `ba-strategy-analysis`, `scripts/ba_blueprint.py`, `data/glossary-itba.csv` (`GL-27`).
- **2.3 Requirements Classification Schema (4 Types):** Business (`OBJ-xx`), Stakeholder (`STK-xx`), Solution (`FR-xx` + `NFR-xx`), and Transition (`TRN-xx`) → `ba-brd-writer`, `ba-strategy-analysis`, `data/glossary-itba.csv` (`GL-28..GL-30`).
- **2.4 Generic Stakeholders (11 Official Roles):** Business Analyst, Customer, Domain SME, End User, Implementation SME, Operational Support, Project Manager, Regulator, Sponsor, Supplier, Tester → `ba-stakeholder-scope/references/babok-11-roles-raci-personas.md`.
- **2.5 Requirements vs. Designs:** Explicit separation of Need (Requirement) vs. Solution (Design) → `docs/en/METHODOLOGY.md`, `data/glossary-itba.csv` (`GL-31`).

---

## 2. Chapters 3–8: All 6 Knowledge Areas & All 30 Tasks (`data/babok-tasks.csv`)

| Task ID | Knowledge Area | Task Name | Primary Repo Skill |
| :-: | :--- | :--- | :--- |
| `3.1` | Business Analysis Planning and Monitoring | Plan Business Analysis Approach | `ba-planning-governance` |
| `3.2` | Business Analysis Planning and Monitoring | Plan Stakeholder Engagement | `ba-stakeholder-scope` |
| `3.3` | Business Analysis Planning and Monitoring | Plan Business Analysis Governance | `ba-planning-governance` |
| `3.4` | Business Analysis Planning and Monitoring | Plan Business Analysis Information Management | `ba-planning-governance` |
| `3.5` | Business Analysis Planning and Monitoring | Identify Business Analysis Performance Improvements | `ba-planning-governance` |
| `4.1` | Elicitation and Collaboration | Prepare for Elicitation | `ba-elicitation-plan` |
| `4.2` | Elicitation and Collaboration | Conduct Elicitation | `ba-elicitation-plan` |
| `4.3` | Elicitation and Collaboration | Confirm Elicitation Results | `ba-meeting-minutes` |
| `4.4` | Elicitation and Collaboration | Communicate Business Analysis Information | `ba-meeting-minutes` |
| `4.5` | Elicitation and Collaboration | Manage Stakeholder Collaboration | `ba-stakeholder-scope` |
| `5.1` | Requirements Life Cycle Management | Trace Requirements | `ba-spec-reviewer` |
| `5.2` | Requirements Life Cycle Management | Maintain Requirements | `ba-planning-governance` |
| `5.3` | Requirements Life Cycle Management | Prioritize Requirements | `ba-brd-writer` |
| `5.4` | Requirements Life Cycle Management | Assess Requirements Changes | `ba-change-request-impact` |
| `5.5` | Requirements Life Cycle Management | Approve Requirements | `ba-spec-reviewer` |
| `6.1` | Strategy Analysis | Analyze Current State | `ba-strategy-analysis` |
| `6.2` | Strategy Analysis | Define Future State | `ba-strategy-analysis` |
| `6.3` | Strategy Analysis | Assess Risks | `ba-risk-analysis` |
| `6.4` | Strategy Analysis | Define Change Strategy | `ba-strategy-analysis` |
| `7.1` | Requirements Analysis and Design Definition | Specify and Model Requirements | `ba-srs-writer` |
| `7.2` | Requirements Analysis and Design Definition | Verify Requirements | `ba-spec-reviewer` |
| `7.3` | Requirements Analysis and Design Definition | Validate Requirements | `ba-spec-reviewer` |
| `7.4` | Requirements Analysis and Design Definition | Define Requirements Architecture | `ba-planning-governance` |
| `7.5` | Requirements Analysis and Design Definition | Define Design Options | `ba-business-case-value` |
| `7.6` | Requirements Analysis and Design Definition | Analyze Potential Value and Recommend Solution | `ba-business-case-value` |
| `8.1` | Solution Evaluation | Measure Solution Performance | `ba-solution-evaluation` |
| `8.2` | Solution Evaluation | Analyze Performance Measures | `ba-solution-evaluation` |
| `8.3` | Solution Evaluation | Assess Solution Limitations | `ba-solution-evaluation` |
| `8.4` | Solution Evaluation | Assess Enterprise Limitations | `ba-solution-evaluation` |
| `8.5` | Solution Evaluation | Recommend Actions to Increase Solution Value | `ba-solution-evaluation` |

---

## 3. Chapter 9: All 6 Categories & All 29 Underlying Competencies (`data/babok-competencies.csv`)

| ID | Category | Competency | Applicable Skills |
| :-: | :--- | :--- | :--- |
| `9.1.1` | Analytical Thinking and Problem Solving | Creative Thinking | `ba-strategy-analysis; ba-elicitation-plan; ba-business-case-value` |
| `9.1.2` | Analytical Thinking and Problem Solving | Decision Making | `ba-business-case-value; ba-decision-rules-model; ba-change-request-impact` |
| `9.1.3` | Analytical Thinking and Problem Solving | Learning | `ba-elicitation-plan; ba-planning-governance` |
| `9.1.4` | Analytical Thinking and Problem Solving | Problem Solving | `ba-strategy-analysis; ba-gap-ooa; ba-solution-evaluation` |
| `9.1.5` | Analytical Thinking and Problem Solving | Systems Thinking | `ba-change-request-impact; ba-solution-evaluation; ba-bpmn-architect` |
| `9.1.6` | Analytical Thinking and Problem Solving | Conceptual Thinking | `ba-gap-ooa; ba-erd-data-model; ba-decision-rules-model` |
| `9.1.7` | Analytical Thinking and Problem Solving | Visual Thinking | `ba-bpmn-architect; ba-uml-state-activity; ba-wireframe-prototype` |
| `9.2.1` | Behavioural Characteristics | Ethics | `ba-brd-writer; ba-rbac-audit-spec; ba-spec-reviewer` |
| `9.2.2` | Behavioural Characteristics | Personal Accountability | `ba-project-orchestrator; ba-planning-governance; ba-meeting-minutes` |
| `9.2.3` | Behavioural Characteristics | Trustworthiness | `ba-elicitation-plan; ba-risk-analysis` |
| `9.2.4` | Behavioural Characteristics | Organization and Time Management | `ba-project-orchestrator; ba-planning-governance` |
| `9.2.5` | Behavioural Characteristics | Adaptability | `ba-planning-governance; ba-project-orchestrator` |
| `9.3.1` | Business Knowledge | Business Acumen | `ba-business-case-value; ba-strategy-analysis` |
| `9.3.2` | Business Knowledge | Industry Knowledge | `ba-brd-writer; ba-rbac-audit-spec; ba-strategy-analysis` |
| `9.3.3` | Business Knowledge | Organization Knowledge | `ba-stakeholder-scope; ba-solution-evaluation` |
| `9.3.4` | Business Knowledge | Solution Knowledge | `ba-api-integration-spec; ba-data-migration-cutover; ba-srs-writer` |
| `9.3.5` | Business Knowledge | Methodology Knowledge | `ba-planning-governance; ba-user-story; ba-project-orchestrator` |
| `9.4.1` | Communication Skills | Verbal Communication | `ba-elicitation-plan; ba-meeting-minutes` |
| `9.4.2` | Communication Skills | Non-Verbal Communication | `ba-elicitation-plan; ba-stakeholder-scope` |
| `9.4.3` | Communication Skills | Written Communication | `ba-brd-writer; ba-srs-writer; ba-usecase-spec; ba-spec-reviewer` |
| `9.4.4` | Communication Skills | Listening | `ba-elicitation-plan; ba-meeting-minutes` |
| `9.5.1` | Interaction Skills | Facilitation | `ba-elicitation-plan; ba-meeting-minutes` |
| `9.5.2` | Interaction Skills | Leadership and Influencing | `ba-brd-writer; ba-change-request-impact; ba-strategy-analysis` |
| `9.5.3` | Interaction Skills | Teamwork | `ba-project-orchestrator; ba-uat-test-suite` |
| `9.5.4` | Interaction Skills | Negotiation and Conflict Resolution | `ba-brd-writer; ba-change-request-impact; ba-business-case-value` |
| `9.5.5` | Interaction Skills | Teaching | `ba-strategy-analysis; ba-uat-test-suite` |
| `9.6.1` | Tools and Technology | Office Productivity Tools and Technology | `ba-project-orchestrator; ba-brd-writer` |
| `9.6.2` | Tools and Technology | Business Analysis Tools and Technology | `ba-bpmn-architect; ba-erd-data-model; ba-wireframe-prototype; ba-sql-analytics-report` |
| `9.6.3` | Tools and Technology | Communication Tools and Technology | `ba-meeting-minutes; ba-planning-governance` |

---

## 4. Chapter 10 & Appendix B: All 50 Techniques (`data/babok-techniques.csv`)

| ID | Technique | Mapped BABOK Tasks | Mapped Repo Skill(s) |
| :-: | :--- | :--- | :--- |
| `10.1` | Acceptance and Evaluation Criteria | 5.5; 6.2; 7.1; 7.2; 7.3; 7.6; 8.1; 8.2; 8.3 | `ba-uat-test-suite; ba-user-story; ba-business-case-value` |
| `10.2` | Backlog Management | 5.3; 7.6 | `ba-user-story` |
| `10.3` | Balanced Scorecard | 6.2; 6.4; 8.1 | `ba-solution-evaluation; ba-strategy-analysis` |
| `10.4` | Benchmarking and Market Analysis | 4.2; 6.1; 6.2; 6.4; 7.5; 8.1; 8.2; 8.3; 8.4 | `ba-solution-evaluation; ba-strategy-analysis` |
| `10.5` | Brainstorming | 3.1; 3.2; 3.3; 3.4; 3.5; 4.1; 4.2; 6.2; 6.3; 6.4; 7.5; 7.6; 8.4 | `ba-elicitation-plan` |
| `10.6` | Business Capability Analysis | 6.1; 6.2; 6.4; 7.1 | `ba-strategy-analysis` |
| `10.7` | Business Cases | 3.1; 5.3; 5.4; 6.2; 6.3; 6.4; 7.6; 8.1 | `ba-business-case-value` |
| `10.8` | Business Model Canvas | 6.1; 6.2; 6.4; 7.1; 7.6 | `ba-strategy-analysis` |
| `10.9` | Business Rules Analysis | 3.2; 4.2; 5.1; 5.2; 5.4; 6.1; 7.1; 8.3 | `ba-decision-rules-model; ba-brd-writer` |
| `10.10` | Collaborative Games | 4.2; 4.5 | `ba-elicitation-plan` |
| `10.11` | Concept Modelling | 4.2; 6.1; 7.1 | `ba-decision-rules-model` |
| `10.12` | Data Dictionary | 7.1 | `ba-erd-data-model` |
| `10.13` | Data Flow Diagrams | 5.2; 7.1 | `ba-decision-rules-model` |
| `10.14` | Data Mining | 4.1; 4.2; 6.1; 8.1; 8.2; 8.3; 8.4; 8.5 | `ba-sql-analytics-report` |
| `10.15` | Data Modelling | 4.2; 5.2; 7.1; 7.4 | `ba-erd-data-model` |
| `10.16` | Decision Analysis | 5.3; 5.4; 5.5; 6.2; 6.3; 6.4; 7.6; 8.1; 8.3; 8.4; 8.5 | `ba-business-case-value; ba-decision-rules-model` |
| `10.17` | Decision Modelling | 6.2; 7.1 | `ba-decision-rules-model` |
| `10.18` | Document Analysis | 3.1; 3.2; 3.3; 4.1; 4.2; 4.3; 5.2; 5.4; 6.1; 6.3; 7.3; 7.5; 8.4 | `ba-elicitation-plan` |
| `10.19` | Estimation | 3.1; 4.1; 5.3; 5.4; 6.4; 7.6 | `ba-business-case-value; ba-user-story` |
| `10.20` | Financial Analysis | 3.1; 5.3; 5.4; 6.1; 6.2; 6.3; 6.4; 7.3; 7.6; 8.5 | `ba-business-case-value` |
| `10.21` | Focus Groups | 4.2; 6.4; 7.6; 8.1; 8.5 | `ba-elicitation-plan` |
| `10.22` | Functional Decomposition | 3.1; 5.1; 5.2; 6.1; 6.2; 6.4; 7.1; 7.4 | `ba-gap-ooa; ba-strategy-analysis` |
| `10.23` | Glossary | 7.1 | `ba-brd-writer` |
| `10.24` | Interface Analysis | 4.2; 5.4; 7.1 | `ba-api-integration-spec; ba-screen-ui-spec` |
| `10.25` | Interviews | 3.1; 3.2; 3.3; 3.4; 3.5; 4.1; 4.2; 4.3; 4.4; 5.3; 5.4; 6.1; 6.2; 6.3; 6.4; 7.4; 7.5; 7.6; 8.2; 8.3; 8.4 | `ba-elicitation-plan` |
| `10.26` | Item Tracking | 3.1; 3.3; 3.4; 3.5; 5.3; 5.4; 5.5; 6.1; 7.2; 7.3; 8.3; 8.4 | `ba-meeting-minutes; ba-risk-analysis` |
| `10.27` | Lessons Learned | 3.1; 3.2; 3.3; 3.4; 3.5; 4.5; 6.1; 6.2; 6.3; 6.4; 7.5; 8.3; 8.4 | `ba-planning-governance; ba-solution-evaluation` |
| `10.28` | Metrics and Key Performance Indicators (KPIs) | 3.5; 6.1; 6.2; 7.2; 7.3; 7.6; 8.1; 8.2 | `ba-sql-analytics-report; ba-solution-evaluation` |
| `10.29` | Mind Mapping | 3.2; 3.4; 4.1; 4.2; 6.1; 6.2; 6.3; 6.4; 7.5 | `ba-elicitation-plan` |
| `10.30` | Non-Functional Requirements Analysis | 7.1; 8.1 | `ba-brd-writer; ba-srs-writer` |
| `10.31` | Observation | 3.5; 4.2; 6.1; 8.1; 8.2; 8.4 | `ba-elicitation-plan` |
| `10.32` | Organizational Modelling | 3.2; 3.3; 6.1; 6.2; 6.4; 7.1; 7.4; 8.4; 8.5 | `ba-stakeholder-scope` |
| `10.33` | Prioritization | 5.3; 8.5 | `ba-brd-writer` |
| `10.34` | Process Analysis | 3.5; 4.2; 6.1; 8.4; 8.5 | `ba-gap-ooa; ba-bpmn-architect` |
| `10.35` | Process Modelling | 3.1; 3.2; 3.3; 3.4; 3.5; 4.2; 5.1; 5.2; 6.1; 6.2; 6.4; 7.1 | `ba-bpmn-architect; ba-uml-state-activity` |
| `10.36` | Prototyping | 4.2; 6.2; 7.1; 8.1 | `ba-wireframe-prototype; ba-screen-ui-spec` |
| `10.37` | Reviews | 3.1; 3.3; 3.5; 4.3; 4.4; 5.5; 7.2; 7.3 | `ba-spec-reviewer` |
| `10.38` | Risk Analysis and Management | 3.1; 3.2; 3.5; 4.1; 4.5; 5.3; 5.4; 6.1; 6.3; 7.3; 7.6; 8.2; 8.3; 8.4; 8.5 | `ba-risk-analysis` |
| `10.39` | Roles and Permissions Matrix | 7.1; 8.4 | `ba-rbac-audit-spec` |
| `10.40` | Root Cause Analysis | 3.5; 6.1; 6.3; 7.1; 7.5; 8.2; 8.3; 8.4 | `ba-strategy-analysis; ba-solution-evaluation` |
| `10.41` | Scope Modelling | 3.1; 3.2; 5.1; 6.1; 6.2; 6.4; 7.1; 7.4 | `ba-stakeholder-scope; ba-strategy-analysis` |
| `10.42` | Sequence Diagrams | 7.1 | `ba-api-integration-spec` |
| `10.43` | Stakeholder List, Map, or Personas | 3.2; 4.1; 4.5; 7.1 | `ba-stakeholder-scope` |
| `10.44` | State Modelling | 7.1 | `ba-uml-state-activity` |
| `10.45` | Survey or Questionnaire | 3.1; 3.2; 3.3; 3.4; 3.5; 4.2; 6.1; 6.2; 6.3; 7.5; 7.6; 8.1; 8.3; 8.4; 8.5 | `ba-elicitation-plan` |
| `10.46` | SWOT Analysis | 6.1; 6.2; 6.4; 7.6; 8.4 | `ba-strategy-analysis` |
| `10.47` | Use Cases and Scenarios | 5.2; 7.1; 8.1 | `ba-usecase-spec` |
| `10.48` | User Stories | 5.2; 7.1 | `ba-user-story` |
| `10.49` | Vendor Assessment | 6.1; 6.2; 6.4; 7.5; 8.1 | `ba-business-case-value` |
| `10.50` | Workshops | 3.1; 3.2; 3.3; 3.4; 3.5; 4.2; 4.3; 4.4; 5.3; 5.4; 5.5; 6.1; 6.2; 6.3; 6.4; 7.4; 7.5; 7.6; 8.4 | `ba-elicitation-plan; ba-meeting-minutes` |

---

## 5. Chapter 11: All 5 Perspectives (`data/babok-perspectives.csv`)

| ID | Perspective | CLI Flag (`scripts/ba_blueprint.py`) | Recommended Skill Pipeline |
| :-: | :--- | :--- | :--- |
| `11.1` | The Agile Perspective | `--perspective agile` | `ba-strategy-analysis -> ba-stakeholder-scope -> ba-user-story -> ba-screen-ui-spec -> ba-wireframe-prototype -> ba-api-integration-spec -> ba-uat-test-suite -> ba-solution-evaluation` |
| `11.2` | The Business Intelligence Perspective | `--perspective bi` | `ba-planning-governance -> ba-stakeholder-scope -> ba-strategy-analysis -> ba-erd-data-model -> ba-sql-analytics-report -> ba-data-migration-cutover -> ba-uat-test-suite -> ba-solution-evaluation` |
| `11.3` | The Information Technology Perspective | `--perspective it` | `ba-planning-governance -> ba-strategy-analysis -> ba-stakeholder-scope -> ba-brd-writer -> ba-srs-writer -> ba-usecase-spec -> ba-screen-ui-spec -> ba-rbac-audit-spec -> ba-erd-data-model -> ba-api-integration-spec -> ba-spec-reviewer -> ba-uat-test-suite -> ba-solution-evaluation` |
| `11.4` | The Business Architecture Perspective | `--perspective business-architecture` | `ba-strategy-analysis -> ba-planning-governance -> ba-risk-analysis -> ba-business-case-value -> ba-decision-rules-model -> ba-gap-ooa -> ba-solution-evaluation` |
| `11.5` | The Business Process Management Perspective | `--perspective bpm` | `ba-strategy-analysis -> ba-stakeholder-scope -> ba-elicitation-plan -> ba-gap-ooa -> ba-bpmn-architect -> ba-decision-rules-model -> ba-brd-writer -> ba-rbac-audit-spec -> ba-solution-evaluation` |
