# USER ACCEPTANCE TESTING (UAT) PLAN, RTM & TEST SUITE

- **Project / Release:** `<Project Name>`
- **Version:** `v1.0 (Draft)`
- **Author (BA):** `<BA Name>`
- **UAT Window & Environment:** `<UAT URL / Sandbox Details>` (`[TO BE CONFIRMED]`)

---

## 1. UAT Entry & Exit Criteria
- **Entry Criteria:**
  - `100%` SIT test cases executed with `0` Blocker/Critical SIT defects open.
  - Synthetic test data, RBAC test accounts (`Maker`, `Checker`, `Viewer`), and partner sandboxes ready.
- **Exit Criteria:**
  - `100%` `Must-Have` `FR-xx` cases `PASS`; `0` Critical and `0` Major open defects.
  - Formal sign-off recorded by Product Owner, Operations, and Compliance.

---

## 2. Bi-Directional Requirements Traceability Matrix (RTM)

| Objective | BR ID | FR ID | UC / US ID | UAT Test Cases (`TC-xx`) |
| :-: | :-: | :-: | :-: | :--- |
| `OBJ-01` | `BR-01` | `FR-01` | `UC-01`, `US-01` | `TC-01` (Happy), `TC-02` (Negative), `TC-03` (Boundary) |
| `OBJ-01` | `BR-02` | `FR-02` | `UC-02`, `US-02` | `TC-04` (Alternative), `TC-05` (RBAC/SoD), `TC-06` (Concurrency) |

---

## 3. Synthetic Test Data Matrix (Zero Production PII)

| Persona / Account | Role / State | Synthetic Identifier | Purpose |
| :--- | :--- | :--- | :--- |
| `Retail User A` | Eligible (`>= 18y`) | Phone `0900000001` | Happy Path & Concurrency (`TC-01`, `TC-06`) |
| `Retail User B` | Boundary (`17y 364d`) | Phone `0900000002` | Boundary age check (`TC-03`) |
| `Ops Maker 01` / `Checker 02` | `ROLE_MAKER` / `ROLE_CHECKER` | `maker01` / `checker02` | 4-Eyes approval & SoD block (`TC-04`, `TC-05`) |

---

## 4. 6-Category UAT Test Cases (`TC-xx`)

| TC ID | Category | Linked FR / UC / BR | Pre-Condition | Test Steps | Expected Result (UI + DB State + Error Code) | Status |
| :-: | :---: | :---: | :--- | :--- | :--- | :---: |
| `TC-01` | Happy Path | `FR-01`, `UC-01`, `BR-01` | Eligible user logged in | Submit valid request | Status transitions to `COMPLETED`; record persisted | `PENDING` |
| `TC-02` | Negative | `FR-01`, `UC-01`, `BR-01` | Active session | Submit invalid format / expired OTP | Rejected with explicit inline error code; no state mutation | `PENDING` |
| `TC-03` | Boundary (BVA) | `FR-01`, `UC-01`, `BR-01` | Boundary inputs (`min-1`, `min`, `max`, `max+1`) | Test each exact threshold | `min-1` & `max+1` rejected (`422`); `min` & `max` accepted | `PENDING` |
| `TC-04` | Alternative | `FR-02`, `UC-02`, `BR-02` | Escalated review item | `maker01` verifies, `checker02` approves | Item moves `APPROVED`; audit log records both actors | `PENDING` |
| `TC-05` | RBAC / SoD | `FR-02`, `UC-02`, `BR-02` | Item verified by `maker01` | `maker01` attempts self-approval | Blocked `403 ERR_SOD_SELF_APPROVAL` | `PENDING` |
| `TC-06` | Concurrency | `FR-02`, `UC-02` | Duplicate parallel `Idempotency-Key` | Trigger simultaneous double-submit | Exactly `1` transaction created; duplicate safely deduplicated | `PENDING` |

---

## 5. Defect Triage SLA & Formal UAT Sign-Off

| Stakeholder Role | Name | Sign-Off Verdict (`APPROVED / REJECTED`) | Signature / Date |
| :--- | :--- | :---: | :---: |
| Product Owner / Sponsor | `<Name>` | `PENDING` | `<YYYY-MM-DD>` |
| Operations / Compliance Lead | `<Name>` | `PENDING` | `<YYYY-MM-DD>` |
| QA / UAT Lead | `<Name>` | `PENDING` | `<YYYY-MM-DD>` |
