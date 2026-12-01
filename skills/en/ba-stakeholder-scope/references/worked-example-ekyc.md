# Worked Example: Stakeholder Register & Scope (Digital Banking eKYC)

> Reference output demonstrating the 10-column Stakeholder Register and App vs. Ops Portal scope split for an online account onboarding initiative.

## 1. Stakeholder Register (10 Columns)

| No. | Name | Role | Category | Needs / Expectations | Power | Interest | Engagement Strategy | Frequency | Strategy Owner |
| :-: | :--- | :--- | :---: | :--- | :---: | :---: | :--- | :--- | :---: |
| 1 | `[TO BE CONFIRMED]` | Head of Digital Banking (Sponsor) | Key | Grow CASA deposits, reduce branch onboarding cost, hit Go-live target | High | Low / Medium | Send concise 1-page executive brief on KPIs, milestones, and major risks; escalate only budget/policy blockers | Bi-weekly | PM |
| 2 | `[TO BE CONFIRMED]` | Product Owner | Key | Deliver smooth < 3-minute eKYC flow with high completion rate | High | High | Frequent elicitation and prototype reviews; require sign-off before any scope or BR changes | Weekly | BA, PM |
| 3 | `[TO BE CONFIRMED]` | Back-Office Verification Staff (Ops) | Primary | Fast case lookup by National ID/Phone, clear *Verify → Approve* flow, minimal manual rework | Low | High | Deep-dive into exception cases (blurry ID, OCR mismatch, spoofing flags); align Ops Portal UX prior to PO sign-off | Weekly (Discovery) | BA |
| 4 | `[TO BE CONFIRMED]` | Legal, Compliance & Risk | Key | Comply with eKYC regulations (transaction limits, audit retention, liveness checks) | High | High | Share Business Rules and Security NFRs early for compliance sign-off before freezing BRD | Milestone Review | BA, PM |
| 5 | `[TO BE CONFIRMED]` | IT / Core Banking & eKYC Vendor | Primary | Clear API contracts, quantified CCU targets, well-defined timeout/retry handling | High | Medium | Pair `BA + Tech Lead`; focus engagement early (NFR/API design) and late (SIT/Deployment) | **As needed** | Tech Lead, BA |
| 6 | Retail Customers | End-Users | Primary | Fast mobile onboarding, minimal steps, clear photo capture guidance | Low | High | Gather behavioral insights and run small-group UAT sessions | Discovery & UAT | BA, PO |

## 2. Channel-Split Scope Matrix

| Channel | In-Scope (Phase 1) | Out-of-Scope (Future Phase) |
| :--- | :--- | :--- |
| **Mobile App (Customer)** | Phone + OTP verification, Chip ID OCR capture, Liveness check, profile review, account number selection, e-contract signing, application status tracking | Foreign/corporate onboarding; physical debit card home delivery; live Video KYC |
| **Ops Portal (Back-Office)** | Case search by Full Name / Phone / National ID / Status / Date Range; **Verify → Approve / Reject** workflow with standardized rejection codes; immutable Audit Log | Executive BI analytics suite; dynamic promotional fee/limit configuration |
