# Strategy Analysis, BACCM & Change Strategy Specification

- **Project Name:** `<Project Name>`
- **Version:** `v1.0`

---

## 1. BACCM™ Framing (6 Core Concepts)

| Core Concept | Initiative Definition |
| :--- | :--- |
| **Need** | High customer drop-off and manual operational overhead in current onboarding workflow. |
| **Change** | Transition from branch/manual verification to automated digital self-service + 4-eyes Ops Portal. |
| **Solution** | Mobile onboarding app, automated OCR/Liveness engine, and Maker-Checker Ops Portal. |
| **Stakeholder** | Retail Customers, Executive Sponsor, Product Owner, Ops Verification Team, Compliance, Core IT. |
| **Value** | Tangible: `-65%` onboarding cost & `< 5 min` turnaround. Intangible: improved brand trust & audit readiness. |
| **Context** | Regulated financial services environment under strict AML/KYC and PII encryption mandates. |

---

## 2. Current State Analysis & Root Cause (BABOK 6.1)
- **Current State Capabilities (`CAP-01`):** Manual paper-based intake taking 2 business days with high rework rate.
- **Root Cause Analysis (5 Whys):**
  1. Why is abandonment > 60%? Because applicants must visit a physical branch to verify IDs.
  2. Why is a branch visit required? Because current systems lack automated OCR and Liveness anti-spoofing.
  3. Why is manual verification slow? Because Ops staff track cases in spreadsheets without structured queues.

### SWOT Analysis
- **Strengths:** Strong retail brand trust and existing Core Banking ledger infrastructure.
- **Weaknesses:** Manual paper handoffs, no Ops audit trail, high cost-to-serve.
- **Opportunities:** Capture mobile-first digital customers 24/7 with instant activation.
- **Threats:** FinTech competitors offering 3-minute onboarding and stricter AML regulatory penalties.

---

## 3. Future State & Enterprise Readiness (BABOK 6.2 & 6.4)
- **Future State (`OBJ-01`, `CAP-02`):** `>= 80%` straight-through digital onboarding in `< 5 minutes` with 100% immutable Audit Logs.
- **Enterprise Readiness Assessment:**
  - **Culture & Operations:** Medium readiness — Ops staff require structured Maker-Checker SOPs and hands-on UAT training.
  - **Technology & Compliance:** High readiness — Core API and encryption standards established.

---

## 4. Change Strategy & Transition Requirements (`TRN-xx`)
- **Transition States:** Phase 1 Pilot (10% traffic + parallel manual fallback) -> Phase 2 Full Rollout.

| Transition ID | Category | Temporary Transition Requirement | Retirement Trigger |
| :-: | :--- | :--- | :--- |
| `TRN-01` | Training | Train 100% of Ops Verification & Checker staff on 4-eyes queue & standardized rejection codes before Go-Live. | Completed prior to Full Rollout |
| `TRN-02` | Parallel Run | Maintain legacy branch intake as fallback channel for 30 days post-launch with daily reconciliation. | Retired 30 days post-stabilization |
