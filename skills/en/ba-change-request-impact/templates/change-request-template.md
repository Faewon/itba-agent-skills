# CHANGE REQUEST (`CR-xx`) & 6-LAYER IMPACT ASSESSMENT

- **CR ID & Title:** `CR-01 — <Short Change Title>`
- **Requester & Department:** `<Stakeholder Name / Role>`
- **Current Project Phase:** `<Design / Mid-Sprint / UAT / Production>`
- **Urgency & Driver:** `<Regulatory Mandatory / High Business Value / UX Enhancement>`
- **Date Logged:** `<YYYY-MM-DD>`

---

## 1. As-Specified (Before) vs. Proposed (After) Baseline Diff

| Affected ID (`BR/FR/SCR/API`) | As-Specified (`Current Signed-Off Baseline`) | Proposed Change (`After CR-01`) |
| :---: | :--- | :--- |
| `FR-01` / `BR-01` | `<Exact behavior in signed-off v1.0 spec>` | `<Exact new/modified behavior requested>` |

---

## 2. Mandatory 6-Layer Impact Assessment

| Impact Layer | Severity (`None/Low/Med/High`) | Detailed Technical & Business Impact |
| :--- | :---: | :--- |
| **1. Business & Compliance Rules (`BR-xx`)** | `<Low/Med/High>` | `<Policy, AML/KYC, accounting, or regulatory changes>` |
| **2. Scope, BRD/SRS & Batch (`FR-xx`, `SYS-xx`)** | `<Low/Med/High>` | `<Modified/added functional modules, BPMN flows, or CRON-xx jobs>` |
| **3. UI Screens, Validation & RBAC (`SCR-xx`)** | `<Low/Med/High>` | `<Screen states, field validations, Maker-Checker RBAC, notifications>` |
| **4. Database Schema (`ERD`) & Data Migration** | `<Low/Med/High>` | `<ALTER TABLE columns, indexes, backfill rule for existing rows>` |
| **5. API Contracts & External Partners (`API-xx`)** | `<Low/Med/High>` | `<Payload changes, mobile app backward-compatibility, vendor APIs>` |
| **6. QA/UAT Regression (`TC-xx`), Effort & Timeline** | `<Low/Med/High>` | `<New/rerun TC-xx + BA/FE/BE/QA person-days + Go-Live delta [TO BE CONFIRMED]>` |

---

## 3. Affected Baseline Artifacts Requiring Version Bump
- `BRD`: `v1.0 -> v1.1`
- `SRS`: `v1.0 -> v1.1`
- `ERD / API Spec`: `v1.0 -> v1.1`
- `UAT Test Suite`: `v1.0 -> v1.1`

---

## 4. Risks & Change Control Board (CCB) Decision
- **Delivery / Rollout Risk:** `<Schedule slip or regression risk if squeezed into current release>`
- **CCB Disposition Options:** `APPROVE` (Current Release) | `DEFER` (Phase 2 / Next Release) | `REJECT`
- **Final CCB Verdict:** `<PENDING / APPROVE / DEFER / REJECT>` — Signed by `<Sponsor, PO, Tech Lead>`
