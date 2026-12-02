# Strategy Analysis & Change Strategy — Digital Bank eKYC Onboarding

## 1. BACCM™ Framing (6 Core Concepts)
- **Need:** Branch-only account opening causes 62% applicant abandonment and 2-business-day turnaround.
- **Change:** Shift from manual branch intake to mobile self-service eKYC + 4-eyes Ops Portal verification.
- **Solution:** Mobile eKYC App, certified OCR/Liveness API, and Maker-Checker Ops Portal.
- **Stakeholder:** Retail Customers, Executive Sponsor, Product Owner, Ops Verification Staff, Compliance, Core IT.
- **Value:** Cut onboarding time to `< 5 min` and reduce unit acquisition cost by `65%` while achieving `100%` auditability.
- **Context:** Regulated banking environment enforcing strict KYC/AML, PII AES-256 encryption, and 4-eyes approval.

## 2. Current State, Root Cause & SWOT (BABOK 6.1)
- **Current State:** Paper forms and physical branch ID verification with manual spreadsheet tracking.
- **Root Cause Analysis (5 Whys):** Abandonment exceeds 60% because customers must visit a branch -> branch visits are needed because no automated OCR/Liveness engine exists -> manual review is slow because Ops lacks a structured 4-eyes queue.
- **SWOT Analysis:**
  - **Strengths:** Trusted retail bank brand and resilient Core Banking ledger.
  - **Weaknesses:** Manual paper handoffs, slow turnaround, no Ops audit trail.
  - **Opportunities:** Capture 24/7 digital-first retail customers at lower unit cost.
  - **Threats:** FinTech neo-banks offering 3-minute onboarding and stricter AML fines.

## 3. Future State, Enterprise Readiness & Transition Requirements (BABOK 6.2 & 6.4)
- **Future State (`OBJ-01`, `OBJ-02`):** `>= 80%` straight-through eKYC completion in `< 5 minutes` with `0` SoD violations.
- **Enterprise Readiness Assessment:** Ops Verification staff require 4-eyes SOP training prior to launch; IT and Compliance readiness is High.
- **`TRN-01` (Training):** Certify 100% of Ops Verification & Approval officers on 4-eyes queue and standardized rejection codes before Go-Live.
- **`TRN-02` (Parallel Run):** Operate branch fallback alongside mobile eKYC for 30 days post-launch with daily reconciliation.
