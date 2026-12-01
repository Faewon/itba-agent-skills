# STAKEHOLDER ANALYSIS & PROJECT SCOPE DEFINITION

- **Project Name:** `<Project Name>`
- **Version:** `v1.0 (Draft)`
- **Date:** `<YYYY-MM-DD>`
- **Prepared By (BA):** `<BA Name>`

---

## 1. Power–Interest Matrix Summary (4 Quadrants)

| Quadrant | Stakeholder Roles | Engagement & Sign-Off Strategy |
| :--- | :--- | :--- |
| **High Power – High Interest (Manage Closely)** | Product Owner, Business Unit Lead, Compliance / Risk | Conduct frequent elicitation & prototype demos; obtain formal sign-off before any scope or business rule changes |
| **High Power – Low Interest (Keep Satisfied)** | Executive Sponsor, C-Level | Send concise bi-weekly executive summary (KPIs, milestones, critical blockers); avoid granular UI debates |
| **Low Power – High Interest (Keep Informed)** | Back-Office Operations (Ops), Customer Support, End-Users | Elicit day-to-day pain points and edge cases early; validate Ops Portal workflows before leadership sign-off |
| **Low Power – Low Interest (Monitor)** | Peripheral / Adjacent Support Teams | Share lightweight milestone updates as needed so no team becomes an unexpected rollout blocker |

---

## 2. 10-Column Stakeholder Register

> **Authoring Guardrail:** Mark unknown personal names as `[TO BE CONFIRMED]`. The `Strategy Owner` column must **ONLY** contain project delivery roles (`PM`, `BA`, `Tech Lead`) — never client stakeholders or sponsors.

| No. | Name | Role | Category | Needs / Expectations | Power | Interest | Engagement Strategy | Frequency | Strategy Owner |
| :-: | :--- | :--- | :---: | :--- | :---: | :---: | :--- | :--- | :---: |
| 1 | `[TO BE CONFIRMED]` | Executive Sponsor | Key | Achieve target business ROI, control budget, hit Go-live milestone | High | Low | Deliver 1-page executive progress brief; escalate only policy or budget blockers | Bi-weekly | PM |
| 2 | `[TO BE CONFIRMED]` | Product Owner / Business Lead | Key | Deliver core business capabilities with smooth user journey | High | High | Run weekly elicitation workshops and prototype walkthroughs; formal scope/BR sign-off | Weekly | BA, PM |
| 3 | `[TO BE CONFIRMED]` | Back-Office Operations (Ops) | Primary | Fast case lookup, clear *Verify → Approve* workflow, standardized rejection reasons, minimal manual rework | Low | High | Deep-dive exception elicitation; validate Ops Portal screens and RBAC permissions early | Weekly (Discovery) | BA |
| 4 | `[TO BE CONFIRMED]` | Legal, Compliance & Security | Key | Regulatory compliance, PII encryption, RBAC, immutable Audit Logs | High | High | Review Business Rules (`BR-xx`) and Security NFRs prior to BRD baseline freeze | Milestone Review | BA, PM |
| 5 | `[TO BE CONFIRMED]` | IT / Infrastructure & Integration | Primary | Clear API contracts, quantified CCU/SLA targets, timeout/retry rules | High | Medium | Pair `BA + Tech Lead`; engage intensively early (NFRs/APIs) and late (SIT/Deployment) | As needed | Tech Lead, BA |
| 6 | `[TO BE CONFIRMED]` | End-Users (Customers) | Primary | Intuitive self-service flow, fast response, clear error recovery | Low | High | Collect journey pain points during discovery and validate usability in pilot UAT | Discovery & UAT | BA |

---

## 3. Channel-Split Scope Matrix (In-Scope vs. Out-of-Scope)

### 3.1. In-Scope (Current Phase)

| System Channel | Core Capabilities Included in Current Phase |
| :--- | :--- |
| **Customer Channel (Mobile App / Web)** | Self-service registration/submission, input validation, status tracking, notifications `[TO BE CONFIRMED]` |
| **Internal Channel (Ops Portal / Back-Office)** | Case search & filtering, **Maker–Checker (Verify → Approve / Reject)** workflow, Role-Based Access Control (RBAC), immutable Audit Log `[TO BE CONFIRMED]` |
| **External Integrations** | Core system / third-party API integrations required for Phase 1 `[TO BE CONFIRMED]` |

### 3.2. Out-of-Scope (Future Phase / Explicitly Excluded)

| System Channel | Capabilities Deferred or Excluded | Rationale / Target Phase |
| :--- | :--- | :--- |
| **Customer Channel (Mobile App / Web)** | Adjacent customer segments or secondary channels not in MVP `[TO BE CONFIRMED]` | Phase 2 |
| **Internal Channel (Ops Portal / Back-Office)** | Advanced BI analytics dashboards, automated dynamic campaign builders `[TO BE CONFIRMED]` | Phase 2 |

---

## 4. Open Questions & Pending Confirmations (`[TO BE CONFIRMED]`)

| ID | Open Question / Missing Information | Target Stakeholder | Status |
| :-: | :--- | :--- | :---: |
| `OQ-01` | `[TO BE CONFIRMED]` Confirm specific named contacts for Sponsor, Product Owner, Ops Lead, Compliance, and IT Lead. | Project Sponsor / PM | Open |
| `OQ-02` | `[TO BE CONFIRMED]` Confirm final sign-off authority matrix between Business Lead and Compliance for Phase 1 scope changes. | Product Owner | Open |
