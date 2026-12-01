# BUSINESS REQUIREMENTS DOCUMENT (BRD)

- **Project Name:** `<Project Name>`
- **Version:** `v1.0 (Draft)`
- **Date:** `<YYYY-MM-DD>`
- **Author (BA):** `<BA Name>`

---

## 1. Executive Summary & Business Objectives
- **Background & Current Pain Points (As-Is):** Summarize current operational bottlenecks and business drivers (`[TO BE CONFIRMED]` for unverified baseline numbers).
- **Business Objectives & KPIs:**
  - `OBJ-01`: Reduce end-to-end processing turnaround time to `< 3 minutes` `[TO BE CONFIRMED]` within 3 months post Go-live.
  - `OBJ-02`: Achieve digital channel completion rate `>= 80%` `[TO BE CONFIRMED]` while maintaining full regulatory compliance.

---

## 2. Project Scope

### 2.1. In-Scope (Current Phase)
- **Customer Channel (Mobile App / Web):** Self-service onboarding/submission, validation, status tracking, notifications.
- **Internal Channel (Ops Portal):** Multi-criteria case lookup, **Maker–Checker (Verify → Approve / Reject)** workflow with standardized reason codes, RBAC, and immutable Audit Logs.

### 2.2. Out-of-Scope (Future Phase / Excluded)
- Secondary customer segments, advanced executive BI analytics suites, and dynamic campaign rule builders (deferred to Phase 2).

---

## 3. Key Stakeholders

| No. | Role / Unit | Primary Interest | Sign-Off Authority |
| :-: | :--- | :--- | :--- |
| 1 | Executive Sponsor | Business ROI, budget, Go-live milestone | Budget & Charter Sign-off |
| 2 | Product Owner / Business Lead | End-to-end user journey, MVP scope, conversion KPIs | BRD & UAT Sign-off |
| 3 | Back-Office Operations (Ops) | Efficient *Verify → Approve* queue, accurate search filters | Ops Portal Workflow Review |
| 4 | Legal, Compliance & Security | Regulatory rules, PII protection, Audit Logs | Compliance & Security Sign-off |

---

## 4. Business Rules (`BR`)

| BR ID | Rule Name | Detailed Conditions & Exceptions | Policy Source |
| :-: | :--- | :--- | :--- |
| `BR-01` | Eligibility & Identity Verification | Only verified eligible applicants meeting regulatory criteria may proceed; failed verification routes to rejection or manual review `[TO BE CONFIRMED]`. | Regulatory Policy / PO |
| `BR-02` | Maker–Checker Four-Eyes Approval | On Ops Portal, the `Verifier` (Maker) and `Approver` (Checker) for any manual override or exception case must be two distinct authenticated staff accounts. | Internal Risk Policy |

---

## 5. Functional Requirements (`FR` — Function List)

> **MoSCoW Guardrail:** Keep `Must` items `<= 70%` of total FR rows so MVP scope remains realistic and negotiable. Always separate `App` vs. `Ops Portal` channels.

| FR ID | Channel (`App` / `Ops Portal`) | Module | Requirement Description | Priority (MoSCoW) | Linked BR / OBJ |
| :-: | :---: | :--- | :--- | :---: | :---: |
| `FR-01` | App | Submission | Allow customers to submit requests, upload required documents, and validate mandatory fields in real time. | Must | `BR-01`, `OBJ-01` |
| `FR-02` | Ops Portal | Verification & Approval | Provide multi-field case search (Full Name, Phone, ID, Status, Date Range) and **Verify → Approve / Reject** workflow with standardized rejection codes. | Must | `BR-02`, `OBJ-02` |
| `FR-03` | App | Status Tracking | Allow customers to track real-time request status and receive push/SMS status notifications. | Should | `OBJ-02` |
| `FR-04` | Ops Portal | Operational Export | Allow authorized Ops Supervisors to export filtered case summaries (masked PII) to CSV for daily reconciliation. | Could | `BR-02` |

---

## 6. Non-Functional Requirements (`NFR` — Non-Function List)

> **Quantification Guardrail:** Every NFR row MUST state measurable numeric thresholds or concrete cryptographic/architectural standards—never write *"fast, secure, user-friendly"*.

| NFR ID | Category | Quantified Target | Verification Method |
| :-: | :---: | :--- | :--- |
| `NFR-01` | Performance & Scalability | Core API response time `p95 < 1.0s` (`< 3.0s` for external OCR/KYC calls) sustaining `1,000 CCU` with `< 1%` error rate `[TO BE CONFIRMED]`. | Automated load test (k6 / JMeter) |
| `NFR-02` | Availability & Recovery | Monthly uptime `>= 99.9%`; disaster recovery targets `RPO <= 15 min` and `RTO <= 2h` `[TO BE CONFIRMED]`. | Infrastructure failover drill & SLA monitoring |
| `NFR-03` | Security & Data Integrity | Enforce `TLS 1.3` in transit, `AES-256` at rest for PII, `Idempotency Key` on all state-mutating APIs, and immutable `Audit Log` retained for `>= 5 years`. | Security penetration test & API integration test |

---

## 7. Assumptions, Security Risks & Open Questions
- **Assumptions & Constraints:** External core/vendor sandbox APIs and test credentials will be available prior to SIT `[TO BE CONFIRMED]`.
- **Security / Data Integrity Pushback Notes:** Reject any stakeholder request allowing staff to collect sensitive customer ID documents over external chat apps (Zalo/WhatsApp/Messenger) for manual upload on Ops Portal; require direct customer upload via authenticated App/Web link instead.
- **Open Questions (`[TO BE CONFIRMED]`):**
  1. `OQ-01`: `[TO BE CONFIRMED]` Confirm exact peak CCU target and SLA maintenance window with IT Infrastructure.
  2. `OQ-02`: `[TO BE CONFIRMED]` Confirm mandatory retention period for rejected application audit records with Compliance.
