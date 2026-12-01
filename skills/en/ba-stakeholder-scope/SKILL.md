---
name: ba-stakeholder-scope
description: >-
  Analyze project stakeholders using the Power-Interest Matrix (4 quadrants), build a standard
  10-column Stakeholder Register, and define In-Scope vs. Out-of-Scope boundaries separating
  Customer App and Ops Portal. Use when kicking off a project, mapping stakeholders, building a
  Stakeholder Register, or defining project scope ("stakeholder", "power interest", "scope",
  "in-scope", "out-of-scope").
---

# BA Stakeholder & Scope Analyst

## Purpose & Context
Helps IT Business Analysts identify all relevant stakeholders, define tailored engagement strategies using the **Power–Interest Matrix**, and establish clear **In-Scope / Out-of-Scope** boundaries before elicitation or BRD authoring.

Refer to the 10-column specification in [references/stakeholder-10-cols.md](./references/stakeholder-10-cols.md) and the full worked example in [references/worked-example-ekyc.md](./references/worked-example-ekyc.md).

## Workflow

1. **Identify & Classify Stakeholders (`Key` / `Primary` / `Secondary`):**
   - Cover all relevant groups: Executive Sponsor, Product Owner / Business Lead, End-Users, Back-office Operations (*Ops Portal*), IT / Infrastructure / Integration, Legal / Compliance / Security, and External Partners (if applicable).
   - If individual names are not yet known, mark `[TO BE CONFIRMED]` or omit the `Name` column — **never invent people's names**.

2. **Map Stakeholders on the Power–Interest Matrix (4 Quadrants):**
   - Follow the quadrant strategies in [references/stakeholder-10-cols.md](./references/stakeholder-10-cols.md).
   - **High Power – High Interest:** Conduct frequent elicitation sessions; obtain explicit sign-off before any major scope or rule changes.
   - **High Power – Low Interest:** Deliver concise, high-level status updates (e.g., bi-weekly); escalate only on critical blockers; avoid overwhelming them with granular details.
   - **Low Power – High Interest:** Elicit detailed day-to-day pain points and edge cases; align solutions with them before presenting to leadership.
   - **Low Power – Low Interest:** Provide lightweight updates as needed; never ignore them completely to prevent unexpected resistance during rollout.

3. **Generate the 10-Column `Stakeholder Register`:**
   - Include all 10 columns: `No. | Name | Role | Category | Needs / Expectations | Power | Interest | Engagement Strategy | Frequency | Strategy Owner`.

4. **Define Scope Boundaries (In-Scope / Out-of-Scope) by Channel:**
   - Produce separate **In-Scope (Current Phase)** and **Out-of-Scope (Future Phase / Excluded)** lists.
   - For systems with both external customers and internal staff, **explicitly separate channels** (e.g., **Customer App / Web** vs. **Ops Portal** covering *Verify → Approve*, RBAC, and Audit Logs).

5. **Quality Gate & Open Questions:**
   - Audit the output against the *Anti-Patterns* below.
   - Conclude with an **Open Questions** list for every `[TO BE CONFIRMED]` item.

## Anti-Patterns & Guardrails
- **NEVER assign a client-side stakeholder to the `Strategy Owner` column:** This column must **only** contain project delivery team members (`PM`, `BA`, `Tech Lead`) who actively execute the engagement strategy.
- **NEVER schedule rigid recurring meetings with IT / Integration teams without purpose:** Set their frequency to **"As needed"** (intensive early for NFRs/APIs and late for SIT/deployment), and pair `BA` with `Tech Lead`.
- **NEVER omit Operations (*Ops*) or Legal/Compliance/Security** in regulated domains (FinTech, Banking, Healthcare).
- **NEVER mix End-User App features with internal Ops Portal features** in an unstructured flat list.

## Expected Deliverables
1. **Power–Interest Matrix Summary** (4 quadrants).
2. **10-Column `Stakeholder Register`** (Markdown table ready for Excel export).
3. **Channel-Split Scope Matrix** (In-Scope vs. Out-of-Scope).
4. **Open Questions (`[TO BE CONFIRMED]`)** ready for handoff to `ba-meeting-minutes` or `ba-brd-writer`.
