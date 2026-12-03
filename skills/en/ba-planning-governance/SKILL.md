---
name: ba-planning-governance
description: >-
  Author a BABOK v3 Business Analysis Planning, Governance, Information Management, and
  Requirements Architecture Plan covering Predictive vs. Adaptive BA Approach (3.1), Decision,
  Change Control & Approval Governance (3.3), Traceability/Reuse/Attributes Information Management
  (3.4), BA Performance Metrics & Lessons Learned (3.5), and Requirements Viewpoints/Views (7.4),
  verified by scripts/validate_ba_plan.py. Trigger when asked for "BA approach", "BA planning and
  monitoring", "BA governance plan", "information management approach", "requirements architecture",
  "requirements reuse", or "BA performance metrics".
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: \"1.1.0\"
  category: planning-governance
  sdlc_phase: phase-0-planning
---

# BA Planning, Governance & Requirements Architecture Specialist (BABOK Ch 3 & 7.4)

## Purpose & Context
Operationalizes **BABOK® Guide v3 Chapter 3 (Business Analysis Planning and Monitoring)** and **Task 7.4 (Define Requirements Architecture)** before elicitation begins. Establishes whether the initiative uses a **Predictive**, **Adaptive**, or **Hybrid** BA Approach, defines who approves requirements and changes, locks down how BA information is traced, attributed, and reused, and defines measurable BA performance KPIs.

### Bundled Resources (5-Component Kit)
- **BA Plan Template:** [templates/ba-planning-governance-template.md](./templates/ba-planning-governance-template.md)
- **BABOK BAPM & Architecture Guide:** [references/babok-bapm-governance-guide.md](./references/babok-bapm-governance-guide.md)
- **Worked Example (eKYC BA Plan):** [references/worked-example-ekyc-ba-plan.md](./references/worked-example-ekyc-ba-plan.md)
- **Static Governance Config:** [assets/ba-governance-config.json](./assets/ba-governance-config.json)
- **Deterministic Validator:** [scripts/validate_ba_plan.py](./scripts/validate_ba_plan.py)

### When NOT to Use (Negative Routing)
- **Do NOT use** to map individual stakeholders on a 10-column Power-Interest Register → use `ba-stakeholder-scope`.
- **Do NOT use** to analyze Current/Future State strategy, SWOT, or Transition Requirements → use `ba-strategy-analysis`.
- **Do NOT use** to run a post-baseline Change Request impact assessment → use `ba-change-request-impact`.

## Workflow

1. **Select BA Approach (BABOK 3.1):**
   - Explicitly declare **Predictive**, **Adaptive**, or **Hybrid** approach based on requirement stability, regulatory formality, complexity, and risk.
   - Define deliverable formality, timing/cadence, and acceptance criteria for BA work.

2. **Define BA Governance Approach (BABOK 3.3):**
   - Specify **Decision-Making authority**, **Change Control Process** (CCB threshold, impact assessment triggers), **Prioritization Approach** (MoSCoW + 8 BABOK bases), and **Approval / Sign-Off workflow**.

3. **Define BA Information Management & Requirements Architecture (BABOK 3.4, 5.2, 7.4):**
   - Specify **Traceability Approach** (4 BABOK relationship types: `Derive`, `Depends`, `Satisfy`, `Validate`), **Requirements Attributes** (`ID`, `Source`, `Priority`, `Status`, `Owner`, `Complexity`, `Risk`), **Requirements Reuse repository**, storage/access controls, and **Requirements Viewpoints & Views**.

4. **Define BA Performance Improvements & Communication Cadence (BABOK 3.5, 4.4, 4.5):**
   - Define measurable BA KPIs (e.g., requirement defect density, sign-off cycle time, traceability completeness) and a Lessons Learned retrospective loop.
   - Review [references/babok-bapm-governance-guide.md](./references/babok-bapm-governance-guide.md) and [references/worked-example-ekyc-ba-plan.md](./references/worked-example-ekyc-ba-plan.md).

5. **Deterministic Validation Loop:**
   ```bash
   python3 ./scripts/validate_ba_plan.py <path/to/ba-plan.md>
   ```
   Pass `--allow-tbc` during early drafts; require `0` unresolved `[TO BE CONFIRMED]` markers at sign-off.

## Anti-Patterns & Guardrails
- **NEVER start elicitation without declaring Predictive vs. Adaptive formality:** Mismatched formality causes either bureaucratic paralysis or audit failures.
- **NEVER leave approval authority ambiguous:** Every baseline artifact must name a specific approving role (Sponsor, PO, Compliance).
- **NEVER omit Requirements Attributes or Reuse strategy:** Unattributed requirements cannot be filtered, traced, or reused across releases.
- **NEVER fabricate governance sign-off dates or tool names:** Flag unknowns as `[TO BE CONFIRMED]`.

## Expected Deliverables
1. Complete BA Planning, Governance & Requirements Architecture Plan validated by [scripts/validate_ba_plan.py](./scripts/validate_ba_plan.py).
2. **Next Step Handoff:** Proceed to `ba-strategy-analysis` and `ba-stakeholder-scope`.
