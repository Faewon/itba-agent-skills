# ELICITATION PLAN & ROLE-TAILORED INTERVIEW GUIDE

- **Project Name:** `<Project / Initiative Name>`
- **Version:** `v1.0 (Draft)`
- **Prepared By (BA):** `<BA Name>`
- **Target Discovery Dates:** `<YYYY-MM-DD to YYYY-MM-DD>`

---

## 1. Elicitation Objectives & Discovery Boundaries
- **Business Context / Trigger:** `<Problem statement, regulatory mandate, or KPI driver>`
- **Measurable Elicitation Objectives:**
  - `EOBJ-01`: Clarify business KPI targets (`OBJ-xx`), budget/timeline constraints, and Day-1 MVP boundaries (`[TO BE CONFIRMED]`).
  - `EOBJ-02`: Uncover operational exception flows, Maker-Checker controls, SLAs, and compliance rules (`BR-xx`).
  - `EOBJ-03`: Validate legacy system interfaces, data quality constraints, batch cut-off windows, and security guardrails.
- **Explicit Discovery Out-of-Scope:** `<Modules, channels, or customer segments excluded from this discovery wave>`

---

## 2. Pre-Interview Document Analysis & Gap Log
*Complete before scheduling stakeholder interviews so sessions focus on gaps rather than documented facts.*

| Gap ID | Source Document Reviewed | Verified Baseline Fact (`DOC-xx`) | Unresolved Gap / Contradiction (`GAP-xx`) | Target Persona |
| :-: | :--- | :--- | :--- | :--- |
| `GAP-01` | `<Existing SOP / Policy>` | `<Known rule extracted from doc>` | `<Ambiguity, outdated clause, or [TO BE CONFIRMED] threshold>` | `OPS-RISK` |
| `GAP-02` | `<API Spec / Incident Log>` | `<Known technical or volume baseline>` | `<Missing error handling, idempotency, or EOD lock window [TO BE CONFIRMED]>` | `IT-CORE` |

---

## 3. Stakeholder & Session Schedule

| Session ID | BABOK Technique | Stakeholder Role & Persona | Duration & Channel | Session Goal & Linked Gaps |
| :-: | :--- | :--- | :--- | :--- |
| `SES-01` | Structured 1-on-1 Interview | `<Project Sponsor / PO>` (`EXEC`) | `45 min` | Align `OBJ-xx` KPIs, deadlines, and scope trade-offs. |
| `SES-02` | Process Observation + Interview | `<Operations / Compliance Lead>` (`OPS-RISK`) | `60 min` | Map As-Is exceptions, Maker-Checker rules, and `GAP-01`. |
| `SES-03` | Interface & Technical Interview | `<Core IT / Architect / InfoSec>` (`IT-CORE`) | `60 min` | Verify legacy APIs, schemas, batch cut-offs, and `GAP-02`. |
| `SES-04` | Facilitated Workshop | `<Cross-Functional Sign-Off Group>` (`ALL`) | `90 min` | Resolve cross-team rule conflicts and lock To-Be decisions. |

---

## 4. Role-Segmented Interview Question Bank (`Q-xx`)
*Guardrail: Formulate open, scenario-based questions (`How`, `What happens when`, `Walk me through`, `Under which conditions`). Keep closed Yes/No questions at `0%` (hard ceiling `<= 40%`).*

| Question ID | Target Persona / Role | Linked Gap | Open / Scenario-Based Primary Question | Conditional Follow-Up Probe |
| :-: | :--- | :-: | :--- | :--- |
| `Q-01` | Sponsor / Executive (`EXEC`) | — | Which measurable business KPIs define success 90 days post-go-live, and how is the current baseline tracked today? | Which requested capability can be deferred to Phase 2 if timeline constraints tighten? |
| `Q-02` | Operations / Compliance (`OPS-RISK`) | `GAP-01` | Walk me through how your team handles exceptions when standard validation fails, and under what conditions is Maker-Checker approval required? | Where do staff currently rely on manual spreadsheets or external chat workarounds to track stuck cases? |
| `Q-03` | IT / Core Systems (`IT-CORE`) | `GAP-02` | How do upstream and Core systems behave during peak retries or EOD batch cut-off windows, and where are duplicate/orphan records prevented? | Which legacy database columns contain nullable or unstandardized values that impact downstream integration? |

---

## 5. Pre-Session Readiness Checklist
- [ ] Pre-read brief and targeted questions sent to participants at least `24 business hours` in advance.
- [ ] Observation floor access and data-masking/recording permissions cleared (if shadowing Operations).
- [ ] Strawman workflow or context diagram prepared to anchor workshop discussion (`SES-04`).
- [ ] Meeting Minutes (`ba-meeting-minutes`) template queued for `24–48h` post-session confirmation.
