---
name: ba-risk-analysis
description: >-
  Conduct BABOK v3 Risk Analysis and Management (Task 6.3 Assess Risks & Technique 10.38) by
  producing a quantified Risk Register (RSK-xx) with Likelihood x Impact Exposure scoring, Risk
  Tolerance thresholds, the 5 official BABOK Risk Treatments (Avoid, Transfer, Mitigate, Accept,
  Increase), named Risk Owners, and structured Assumptions (ASM-xx), Constraints (CON-xx), and
  Dependencies (DEP-xx) logs verified by scripts/validate_risk_register.py. Trigger when asked for
  "risk analysis", "risk register", "assess risks", "risk mitigation plan", "RAID log", or
  "assumptions and constraints log".
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: \"1.1.0\"
  category: risk-governance
  sdlc_phase: phase-0-strategy
---

# BABOK v3 Risk Analysis & RAID Register Specialist (Task 6.3 & Technique 10.38)

## Purpose & Context
Operationalizes **BABOK® Guide v3 Task 6.3 (Assess Risks)** and **Technique 10.38 (Risk Analysis and Management)** to systematically uncover uncertainties that threaten business value, score them objectively (`Likelihood × Impact = Exposure`), evaluate them against **Risk Tolerance**, assign one of the **5 BABOK Risk Treatments**, and separate **Assumptions (`ASM-xx`)**, **Constraints (`CON-xx`)**, and **Dependencies (`DEP-xx`)**.

### Bundled Resources (5-Component Kit)
- **Risk Register Template:** [templates/risk-register-template.md](./templates/risk-register-template.md)
- **BABOK Risk Scoring & Treatments Guide:** [references/babok-risk-treatments-guide.md](./references/babok-risk-treatments-guide.md)
- **Worked Example (eKYC Risks):** [references/worked-example-ekyc-risks.md](./references/worked-example-ekyc-risks.md)
- **Risk Scoring Matrix Config:** [assets/risk-scoring-matrix.json](./assets/risk-scoring-matrix.json)
- **Deterministic Validator:** [scripts/validate_risk_register.py](./scripts/validate_risk_register.py)

### When NOT to Use (Negative Routing)
- **Do NOT use** for post-baseline scope change impact analysis across 6 layers → use `ba-change-request-impact`.
- **Do NOT use** for financial ROI/NPV/TCO comparison across design options → use `ba-business-case-value`.

## Workflow

1. **Define Enterprise Risk Tolerance:**
   - State whether the sponsor/domain is `Risk-Averse` (e.g., regulated banking), `Risk-Neutral`, or `Risk-Seeking`, and set the Exposure threshold requiring mandatory mitigation (e.g., `Score >= 12`).

2. **Build the Quantified Risk Register (`RSK-01..`):**
   - Score every risk on a `1–5` **Likelihood** scale and `1–5` **Impact** scale (`Exposure = L × I`).
   - Assign one of the **5 official BABOK v3 Risk Treatments**: `Avoid`, `Transfer`, `Mitigate`, `Accept`, or `Increase` (for positive opportunity risks).
   - Assign a **named Risk Owner** and concrete **Mitigation / Contingency Plan** to every risk.

3. **Separate Assumptions (`ASM-xx`), Constraints (`CON-xx`), and Dependencies (`DEP-xx`):**
   - Document testable assumptions, hard regulatory/budget/timeline constraints, and external vendor/system dependencies.
   - Reference [references/babok-risk-treatments-guide.md](./references/babok-risk-treatments-guide.md) and [references/worked-example-ekyc-risks.md](./references/worked-example-ekyc-risks.md).

4. **Deterministic Validation Loop:**
   ```bash
   python3 ./scripts/validate_risk_register.py <path/to/risk-register.md>
   ```

## Anti-Patterns & Guardrails
- **NEVER list risks without a valid BABOK Treatment and named Owner:** Unowned risks are ignored until production failure.
- **NEVER assign `Accept` without justification to Critical/High exposure risks (`>= 12`) in regulated domains.**
- **NEVER conflate Assumptions (`ASM-xx`) with Constraints (`CON-xx`):** Assumptions are believed true but unverified; constraints are hard non-negotiable limits.
- **NEVER leave Exposure math inconsistent with `Likelihood × Impact`.**

## Expected Deliverables
1. Quantified Risk Register & RAID Log validated by [scripts/validate_risk_register.py](./scripts/validate_risk_register.py).
2. **Next Step Handoff:** Feed Risk Analysis Results into `ba-strategy-analysis` (Change Strategy) and `ba-business-case-value`.
