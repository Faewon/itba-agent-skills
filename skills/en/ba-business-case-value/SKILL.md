---
name: ba-business-case-value
description: >-
  Author BABOK v3 Business Cases, Design Options Analysis (Task 7.5 Create vs. Purchase vs. Hybrid
  & Requirements Allocation), Financial Analysis (Task 7.6 & Technique 10.20: ROI, NPV, IRR,
  Payback Period, TCO, Cost-Benefit), Weighted Decision Analysis (10.16), Estimation (10.19), and
  Vendor Assessment / COTS RFP Scorecards (10.49), verified by scripts/validate_business_case.py.
  Trigger when asked for "business case", "ROI NPV IRR payback", "financial analysis", "design
  options", "build vs buy", "vendor assessment", "RFP scorecard", or "recommend solution".
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: \"1.1.0\"
  category: strategy-analysis
  sdlc_phase: phase-2-analysis
---

# BABOK v3 Business Case, Design Options & Financial Value Specialist (Tasks 7.5–7.6)

## Purpose & Context
Operationalizes **BABOK® Guide v3 Tasks 7.5 (Define Design Options)** and **7.6 (Analyze Potential Value and Recommend Solution)** alongside **Business Cases (`10.7`)**, **Decision Analysis (`10.16`)**, **Estimation (`10.19`)**, **Financial Analysis (`10.20`)**, and **Vendor Assessment (`10.49`)**. Produces objective, executive-ready Build vs. Buy vs. Hybrid comparisons backed by exact financial calculations and weighted scorecards.

### Bundled Resources (5-Component Kit)
- **Business Case & Options Template:** [templates/business-case-options-template.md](./templates/business-case-options-template.md)
- **Financial Formulas & Vendor RFP Guide:** [references/babok-financial-options-guide.md](./references/babok-financial-options-guide.md)
- **Worked Example (eKYC Business Case):** [references/worked-example-ekyc-business-case.md](./references/worked-example-ekyc-business-case.md)
- **Financial Formula Config:** [assets/financial-formulas-config.json](./assets/financial-formulas-config.json)
- **Deterministic Validator:** [scripts/validate_business_case.py](./scripts/validate_business_case.py)

### When NOT to Use (Negative Routing)
- **Do NOT use** for Current/Future State SWOT, BACCM, or Transition Requirements → use `ba-strategy-analysis`.
- **Do NOT use** for post-launch actual KPI variance evaluation → use `ba-solution-evaluation`.

## Workflow

1. **Define >= 2 Design Options + Do-Nothing Baseline (`OPT-00`, `OPT-01`, `OPT-02`...):**
   - Explicitly evaluate **Do Nothing (`OPT-00`)**, **Create / Custom Build**, **Purchase / COTS Vendor**, and/or **Hybrid Combination**, including Requirements Allocation across solution components.

2. **Compute Full Financial Analysis (BABOK 10.20):**
   - Calculate **Cost of Change**, **3-Year / 5-Year TCO**, **ROI (%)**, **NPV**, **IRR (%)**, and **Payback Period (months)** using transparent assumptions (flag unconfirmed discount rates or vendor quotes as `[TO BE CONFIRMED]`).

3. **Run Weighted Decision Analysis & Vendor Assessment (BABOK 10.16 & 10.49):**
   - Build a Weighted Decision Matrix whose criteria weights sum to **`100%`** covering Functional Fit, Compliance/Security, TCO, Time-to-Market, and Vendor Stability/Licensing.

4. **Issue an Evidence-Backed Solution Recommendation:**
   - Clearly state the recommended option, trade-offs accepted, and key risks. Refer to [references/babok-financial-options-guide.md](./references/babok-financial-options-guide.md) and [references/worked-example-ekyc-business-case.md](./references/worked-example-ekyc-business-case.md).

5. **Deterministic Validation Loop:**
   ```bash
   python3 ./scripts/validate_business_case.py <path/to/business-case.md>
   ```

## Anti-Patterns & Guardrails
- **NEVER present only a single favoured option:** Always compare at least 2 viable alternatives against a **Do Nothing** baseline.
- **NEVER omit TCO, NPV, ROI, or Payback Period:** Initial build cost alone hides multi-year licensing and operational drag.
- **NEVER let Weighted Decision Matrix weights sum to anything other than `100%`.**
- **NEVER fabricate vendor pricing or corporate discount rates:** Mark unconfirmed inputs as `[TO BE CONFIRMED]`.

## Expected Deliverables
1. Quantified Business Case, Design Options & Vendor Scorecard validated by [scripts/validate_business_case.py](./scripts/validate_business_case.py).
2. **Next Step Handoff:** Proceed to `ba-brd-writer` and `ba-srs-writer` for the approved option.
