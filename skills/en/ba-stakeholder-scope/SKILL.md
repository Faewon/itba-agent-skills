---
name: ba-stakeholder-scope
description: >-
  Analyze project stakeholders using the Power-Interest Matrix (4 quadrants), build a 10-column
  ITBA Stakeholder Register, and define channel-split In-Scope vs. Out-of-Scope boundaries
  separating Customer App and Ops Portal. Trigger when kicking off a project, mapping stakeholders,
  or scoping phases ("stakeholder register", "power-interest", "in-scope", "out-of-scope",
  "bên liên quan", "phạm vi dự án").
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: \"1.1.0\"
  category: discovery-elicitation
  sdlc_phase: phase-1-initiation
---

# BA Stakeholder & Scope Analyst

## Purpose & Context
Helps IT Business Analysts identify all project stakeholders, define tailored engagement strategies using the **Power–Interest Matrix**, and establish clear **In-Scope / Out-of-Scope** boundaries before elicitation workshops or BRD authoring.

### Bundled Resources (5-Component Kit)
- **Output Template:** [templates/stakeholder-scope-template.md](./templates/stakeholder-scope-template.md)
- **10-Column Spec & Matrix Playbook:** [references/stakeholder-10-cols.md](./references/stakeholder-10-cols.md)
- **Worked eKYC Example:** [references/worked-example-ekyc.md](./references/worked-example-ekyc.md)
- **Deterministic Validator:** [scripts/validate_stakeholder_register.py](./scripts/validate_stakeholder_register.py)

## When NOT to Use (Negative Routing)
- **Do NOT use** to prepare workshop interview scripts or elicitation agendas → use `ba-elicitation-plan`.
- **Do NOT use** to convert post-meeting raw notes or transcripts into decisions and action items → use `ba-meeting-minutes`.
- **Do NOT use** to author detailed `BR-xx`, `FR-xx`, and quantified `NFR-xx` specifications → use `ba-brd-writer` (or `ba-srs-writer` for technical screen/API specs).
- **Do NOT use** for 5-dimension As-Is/To-Be GAP matrices or domain object tables → use `ba-gap-ooa`.
- **Do NOT use** to draw BPMN 2.0 swimlane process diagrams → use `ba-bpmn-architect`.

## Workflow

1. **Identify & Classify Stakeholders (`Key` / `Primary` / `Secondary`):**
   - Cover all relevant groups: Executive Sponsor, Product Owner / Business Lead, End-Users, Back-Office Operations (*Ops Portal*), IT / Infrastructure / Integration, Legal / Compliance / Security, and External Partners (if applicable).
   - If individual names are not yet known, mark `[TO BE CONFIRMED]` — **never invent people's names**.

2. **Map Stakeholders on the Power–Interest Matrix (4 Quadrants):**
   - Follow the quadrant strategies in [references/stakeholder-10-cols.md](./references/stakeholder-10-cols.md):
     - **High Power – High Interest:** Conduct frequent elicitation sessions; obtain explicit sign-off before any major scope or business rule changes.
     - **High Power – Low Interest:** Deliver concise, high-level status updates (e.g., bi-weekly); escalate only critical budget/policy blockers; avoid overwhelming them with granular screen details.
     - **Low Power – High Interest:** Elicit detailed day-to-day pain points and edge cases; align workflows with them before presenting to leadership.
     - **Low Power – Low Interest:** Provide lightweight updates as needed; never ignore them completely to prevent unexpected resistance during rollout.

3. **Generate the 10-Column `Stakeholder Register`:**
   - Author from [templates/stakeholder-scope-template.md](./templates/stakeholder-scope-template.md) with all 10 columns:
     `No. | Name | Role | Category | Needs / Expectations | Power | Interest | Engagement Strategy | Frequency | Strategy Owner`.

4. **Define Scope Boundaries (In-Scope / Out-of-Scope) by Channel:**
   - Produce explicit **In-Scope (Current Phase)** and **Out-of-Scope (Future Phase / Excluded)** sections.
   - For systems serving both external customers and internal staff, **explicitly separate channels** (e.g., **Customer App / Web** vs. **Ops Portal** covering *Verify → Approve*, RBAC, and Audit Logs).

5. **Deterministic Validation & Open Questions Gate:**
   - Audit output against the *Anti-Patterns* below and list every `[TO BE CONFIRMED]` item under **Open Questions**.
   - When writing to a Markdown file, run the standalone validator before delivery:
     ```bash
     python3 ./scripts/validate_stakeholder_register.py <path/to/stakeholder-scope.md>
     ```
   - Fix any reported column, `Strategy Owner`, or scope boundary errors until exit code is `0`.

- **Static Config / Schema (`assets/`):** [stakeholder-register-config.json](./assets/stakeholder-register-config.json) — Static 10-column register & Power–Interest config.

## Anti-Patterns & Guardrails
- **NEVER assign a client-side stakeholder to the `Strategy Owner` column:** This column must **only** contain project delivery team members (`PM`, `BA`, `Tech Lead`) who actively execute the engagement strategy—never Sponsors, Customers, or client-side POs.
- **NEVER schedule rigid recurring meetings with IT / Integration teams without purpose:** Set their frequency to **"As needed"** (intensive early for NFRs/APIs and late for SIT/deployment), and pair `BA` with `Tech Lead`.
- **NEVER omit Operations (*Ops*) or Legal/Compliance/Security** in regulated domains (FinTech, Banking, Healthcare).
- **NEVER mix End-User App features with internal Ops Portal features** in an unstructured flat list.
- **NEVER fabricate stakeholder names, sign-off authorities, or phase dates:** Always tag missing facts with `[TO BE CONFIRMED]`.

## Expected Deliverables
1. **Power–Interest Matrix Summary** (4 quadrants).
2. **10-Column `Stakeholder Register`** validated by [scripts/validate_stakeholder_register.py](./scripts/validate_stakeholder_register.py).
3. **Channel-Split Scope Matrix** (In-Scope vs. Out-of-Scope across Customer App vs. Ops Portal).
4. **Open Questions (`[TO BE CONFIRMED]`)** ready for handoff to `ba-meeting-minutes` or `ba-brd-writer`.

### BABOK v3 Stakeholder & Scope Extensions
- Cross-check all **11 BABOK Stakeholder Roles**, **RACI Matrix**, **Onion Diagram**, **Personas**, **Organizational Modelling (`10.32`)**, and **Scope Modelling (`10.41`)** in [references/babok-11-roles-raci-personas.md](./references/babok-11-roles-raci-personas.md).
