# BABOK v3 Elicitation Techniques, Sequencing & Question Design Rules

## 1. Technique Selection Matrix (BABOK v3 Aligned)

Choosing the wrong elicitation technique wastes stakeholder goodwill and produces shallow requirements. Match the technique to the **information source**, **stakeholder seniority**, and **cross-unit conflict level**:

| BABOK Technique | Best Used When | Poor Fit / Risk | Mandatory BA Preparation |
| :--- | :--- | :--- | :--- |
| **Document Analysis** | SOPs, regulatory circulars, legacy user guides, DB schemas, or production ticket logs already exist. | Documents are 5+ years outdated (treat as hypothesis, not ground truth). | Log `DOC-xx` baseline facts and `GAP-xx` contradictions *before* booking human time. |
| **Structured 1-on-1 Interview** | Probing sensitive KPIs with Sponsors, uncovering fraud/compliance rules, or exploring political pain points. | Resolving cross-department handoff disputes (creates "he-said-she-said" loops). | Role-tailored `Q-xx` guide (8–12 open questions per 45–60 min slot) sent 24h ahead. |
| **Facilitated Workshop** | Reconciling conflicting rules across Product, Ops, Risk, Compliance, and IT to reach `DEC-xx` sign-off. | Unfocused discovery with >12 attendees and no strawman flow on screen. | Pre-read strawman diagram, strict timeboxing, Parking Lot list, and named tie-breaker. |
| **Process Observation (Job Shadowing)** | Frontline Ops/Branch staff perform high-volume tasks with undocumented muscle-memory steps or Excel side-sheets. | Low-frequency annual compliance events that cannot be observed live. | Silent/active observation checklist tracking screen switches, copy-paste steps, and error workarounds. |
| **Interface Analysis** | Integrating with Core Banking, Payment Gateways, National ID registries, CRM, or Data Warehouses. | Early business ideation before capabilities are bounded. | Inventory upstream/downstream systems, sync vs. async patterns, cut-off windows, and error codes. |
| **Survey / Questionnaire** | Quantifying pain-point frequency across 50+ branch tellers, merchants, or customer support agents. | Discovering complex conditional business rules (`BR-xx`) or exception logic. | Closed Likert/multiple-choice metrics paired with 1–2 optional free-text failure examples. |

---

## 2. Recommended Discovery Sequencing

Always run elicitation in **convergent waves** rather than random calendar availability:

1. **Wave 0 — Silent Pre-Read (`Document Analysis` + `Interface Inventory`):** Extract `DOC-xx` and `GAP-xx` with zero stakeholder meetings.
2. **Wave 1 — Strategic Guardrails (`Sponsor / Executive 1-on-1`):** Lock business objectives (`OBJ-xx`), regulatory drop-dead dates, target KPIs, and explicit Out-of-Scope boundaries.
3. **Wave 2 — Reality & Risk Deep-Dive (`Observation` + `Ops / Risk / Compliance Interviews`):** Uncover real As-Is exceptions, Maker-Checker rules, fraud vectors, SLA bottlenecks, and peak volumes.
4. **Wave 3 — Technical Feasibility (`IT / Core / Security Interviews`):** Validate legacy API availability, EOD batch windows, data quality debt, and non-functional constraints.
5. **Wave 4 — Cross-Functional Alignment (`Facilitated Workshop`):** Put Ops, Compliance, Product, and IT in one room *only* to resolve documented conflicts (`GAP-xx`) and lock To-Be trade-offs.

---

## 3. Persona-Segmented Question Architecture

Every stakeholder views the system through a distinct risk lens. Tailor vocabulary and depth accordingly:

### A. Sponsor / Executive (`EXEC`)
- **Focus:** Strategic value, cost of delay, regulatory exposure, KPI targets, MVP cut-line.
- **Avoid:** Field validation regexes, HTTP status codes, database table names.
- **High-Signal Question Stems:**
  - *"Which measurable metric (`OBJ-xx`) defines success 90 days post-launch, and how is that baseline measured today?"*
  - *"If Core Banking constraints force a trade-off before the regulatory deadline, which capability must ship on Day 1 versus Phase 2?"*

### B. Operations / Risk / Compliance (`OPS-RISK`)
- **Focus:** Maker-Checker controls, audit trails, exception queues, manual overrides, cut-off SLA breaches, fraud patterns.
- **Avoid:** Assuming the "Happy Path" represents 100% of daily work (exceptions consume 80% of Ops effort).
- **High-Signal Question Stems:**
  - *"Walk me through the most complex exception your team handled last week—what triggered it, and how did you verify before approving?"*
  - *"Under which threshold or risk flag must a case require dual control (Maker-Checker) versus straight-through processing (STP)?"*
  - *"Where do operators currently export data to Excel or message another team on chat because the current portal lacks visibility?"*

### C. IT / Core Systems / Security (`IT-CORE`)
- **Focus:** System of Record (SoR), sync vs. async APIs, idempotency, Core EOD batch locks, data cleanliness, PII encryption, rate limits.
- **Avoid:** Asking IT to invent business policy or compliance rules on behalf of Risk.
- **High-Signal Question Stems:**
  - *"During Core Banking EOD cut-off (`23:00–00:30` or actual window), how do upstream channels queue or reject account-creation requests?"*
  - *"Which fields in the legacy CIF table contain nullable, duplicate, or unstandardized values that would break downstream matching?"*
  - *"How is idempotency enforced today if mobile clients retry timed-out requests over unstable 4G connections?"*

---

## 4. Rewriting Anti-Pattern Questions (Funnel & Probing Technique)

| Anti-Pattern Type | Weak / Biased Question (NEVER Ask) | Strong ITBA Open + Probing Rewrite |
| :--- | :--- | :--- |
| **Closed Yes/No** | *"Do you want an email notification when an eKYC review fails?"* | *"When an eKYC application fails verification, who needs to take action, within what SLA, and through which channel do they reliably respond?"* |
| **Solution-Biased** | *"Should we add a 'Force Approve' button on the Ops dashboard?"* | *"What happens when a VIP customer's chipped ID chip cannot be read via NFC—under what compliance evidence can an application still proceed, and who authorizes it?"* |
| **Vague NFR Fishing** | *"Does the system need to be fast and handle high traffic?"* | *"What was the highest concurrent submission spike during last year's promotional campaign, and at what response delay do applicants abandon the flow?"* |
| **Compound Multi-Ask** | *"Can users edit phone numbers and how does OTP work and does Core sync immediately?"* | Split into separate `Q-xx`: (1) post-submission edit eligibility rule, (2) authentication factor policy, (3) Core CIF synchronization timing. |

---

## BABOK v3 Full 9-Technique Elicitation Playbook
1. **Brainstorming (`10.5`):** Divergent idea generation without premature critique, followed by clustering and ranking.
2. **Collaborative Games (`10.10`):** Product Box, Affinity Mapping, Fishbowl, Buy-a-Feature to surface hidden priorities.
3. **Document Analysis (`10.18`):** Mine existing SOPs, regulations, forms, and system logs *before* meetings to build the Document Gap Log.
4. **Focus Groups (`10.21`):** Moderated 6–12 person qualitative sessions for customer/user attitudes (requires neutral Moderator + Recorder).
5. **Interviews (`10.25`):** Structured or unstructured 1:1 deep dives with open probing questions (`<= 40%` closed Yes/No).
6. **Mind Mapping (`10.29`):** Visual radiating synthesis of topics/sub-topics during live discovery sessions.
7. **Observation (`10.31`):** Active or passive workplace shadowing to uncover tacit workarounds users forget to mention.
8. **Survey or Questionnaire (`10.45`):** Scalable quantitative elicitation across large geographically distributed user groups.
9. **Workshops (`10.50`):** Timeboxed facilitated cross-functional sessions (Facilitator, Scribe, Sponsor, SMEs) to reach rapid consensus.
