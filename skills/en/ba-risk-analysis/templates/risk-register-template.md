# Risk Analysis & RAID Register Specification

- **Project Name:** `<Project Name>`
- **Enterprise Risk Tolerance:** `Risk-Averse` (Mandatory mitigation required for Exposure `>= 12`)

---

## 1. Quantified Risk Register (`RSK-xx`)

| Risk ID | Risk Description | Likelihood (1-5) | Impact (1-5) | Exposure | Treatment | Mitigation / Contingency Plan | Owner |
| :-: | :--- | :-: | :-: | :-: | :-: | :--- | :--- |
| `RSK-01` | External OCR / Liveness API outage or latency spike during peak onboarding | 4 | 4 | 16 | Mitigate | Configure 3s timeout, 2x retry, and automatic fallback to Ops manual review queue | Tech Lead |
| `RSK-02` | Staff bypass security by collecting customer KYC photos over external chat apps | 4 | 5 | 20 | Avoid | Disable proxy image upload in Ops Portal; enforce encrypted customer self-resubmission | Compliance Lead |
| `RSK-03` | Third-party SMS gateway SLA breach delays OTP delivery | 3 | 3 | 9 | Transfer | Enforce contractual SLA credits and configure secondary SMS aggregator | Ops Manager |

---

## 2. Assumptions (`ASM-xx`), Constraints (`CON-xx`) & Dependencies (`DEP-xx`)
- **`ASM-01` (Assumption):** External OCR vendor sustains `>= 99.9%` uptime and `< 2.5s` p95 response time.
- **`CON-01` (Constraint):** All PII must be encrypted with `AES-256` at rest and stored within domestic data residency boundaries.
- **`DEP-01` (Dependency):** Core Banking CIF creation API sandbox must be delivered 4 weeks prior to SIT.
