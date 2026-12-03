---
name: ba-solution-evaluation
description: >-
  Conduct BABOK v3 Solution Evaluation across all 5 Chapter 8 tasks — Measure Solution Performance
  (8.1), Analyze Performance Measures (8.2), Assess Solution Limitations (8.3: SLIM-xx), Assess
  Enterprise Limitations (8.4: ELIM-xx covering culture, org structure & operations), and Recommend
  Actions to Increase Solution Value (8.5: Optimize, Org Change, Eliminate Waste, or Retire Solution
  with Sunk Cost discipline) — using a 4-dimension Balanced Scorecard (10.3), Benchmarking (10.4),
  and Lessons Learned (10.27), verified by scripts/validate_solution_eval.py. Trigger when asked for
  "solution evaluation", "post-launch KPI review", "balanced scorecard", "solution limitations",
  "enterprise limitations", "value realization review", or "retire solution".
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: \"1.1.0\"
  category: solution-evaluation
  sdlc_phase: phase-8-post-launch
---

# BABOK v3 Solution Evaluation & Value Realization Specialist (Chapter 8)

## Purpose & Context
Operationalizes **ALL 5 Tasks of BABOK® Guide v3 Chapter 8 (Solution Evaluation `8.1`–`8.5`)** post-launch (or during Pilot/Beta releases). Measures actual value delivered against business objectives across a **4-Dimension Balanced Scorecard (`10.3`)**, strictly separates internal **Solution Limitations (`SLIM-xx`)** from external **Enterprise Limitations (`ELIM-xx`)**, and issues objective **Value-Increase Recommendations** free from the **Sunk Cost Fallacy**.

### Bundled Resources (5-Component Kit)
- **Solution Evaluation Template:** [templates/solution-evaluation-template.md](./templates/solution-evaluation-template.md)
- **BABOK Ch 8 & Balanced Scorecard Guide:** [references/babok-solution-evaluation-guide.md](./references/babok-solution-evaluation-guide.md)
- **Worked Example (eKYC 90-Day Post-Launch Review):** [references/worked-example-ekyc-postlaunch-eval.md](./references/worked-example-ekyc-postlaunch-eval.md)
- **Balanced Scorecard Config:** [assets/balanced-scorecard-config.json](./assets/balanced-scorecard-config.json)
- **Deterministic Validator:** [scripts/validate_solution_eval.py](./scripts/validate_solution_eval.py)

### When NOT to Use (Negative Routing)
- **Do NOT use** for pre-launch UAT testing before Go-Live → use `ba-uat-test-suite`.
- **Do NOT use** for pre-build financial investment justification → use `ba-business-case-value`.

## Workflow

1. **Measure & Analyze Performance Across the 4-Dimension Balanced Scorecard (BABOK 8.1, 8.2, 10.3):**
   - Track quantified Target vs. Actual KPIs (`KPI-xx`) and Variance across all 4 dimensions: **Financial**, **Customer**, **Internal Business Process**, and **Learning & Growth**.

2. **Assess Internal Solution Limitations (`SLIM-xx` — BABOK 8.3):**
   - Identify internal software defects, component bottlenecks, latency spikes, or usability friction restricting value delivery.

3. **Assess External Enterprise Limitations (`ELIM-xx` — BABOK 8.4):**
   - Evaluate enterprise culture resistance, misaligned incentives, org structure handoffs, training gaps, or operational SOP friction outside the software itself.

4. **Recommend Actions to Increase Solution Value (BABOK 8.5):**
   - Choose among official BABOK dispositions: *Do Nothing*, *Organizational Change*, *Reduce Complexity*, *Eliminate Redundancy*, *Avoid Waste*, *Identify Additional Capabilities*, or *Retire Solution* — explicitly stating **Sunk Cost** neutrality. Refer to [references/babok-solution-evaluation-guide.md](./references/babok-solution-evaluation-guide.md) and [references/worked-example-ekyc-postlaunch-eval.md](./references/worked-example-ekyc-postlaunch-eval.md).

5. **Deterministic Validation Loop:**
   ```bash
   python3 ./scripts/validate_solution_eval.py <path/to/solution-evaluation.md>
   ```

## Anti-Patterns & Guardrails
- **NEVER blame software alone without checking Enterprise Limitations (`ELIM-xx`):** Many KPI misses stem from staff incentives, culture, or SOP friction rather than code bugs.
- **NEVER fall for the Sunk Cost Fallacy:** Past budget already spent must never justify funding a failing solution over retiring or pivoting it.
- **NEVER report vanity metrics without Target vs. Actual variance across all 4 Balanced Scorecard dimensions.**

## Expected Deliverables
1. Complete Post-Launch Solution Evaluation Report validated by [scripts/validate_solution_eval.py](./scripts/validate_solution_eval.py).
2. **Next Step Handoff:** Feed approved enhancement recommendations into `ba-change-request-impact` or next-cycle `ba-strategy-analysis`.
