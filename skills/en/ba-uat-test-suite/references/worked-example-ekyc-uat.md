# Worked Example: Digital Banking eKYC Onboarding — UAT Plan, RTM & Test Suite

- **Project:** ABC Digital Bank — Retail Mobile eKYC Onboarding (`v1.0 Sign-Off`)
- **UAT Environment:** `uat-ekyc.abcbank.internal` (Mock SMS OTP `Fixed/Sandbox`, Mock OCR Scorer, Core UAT Sandbox)

---

## 1. Entry & Exit Criteria
- **Entry Criteria:** `100%` SIT cases executed (`0` Critical/Major SIT defects open); test accounts `maker_uat_01`, `checker_uat_02`, `dual_role_uat_03` provisioned; synthetic ID cards printed.
- **Exit Criteria:** `100%` `Must-Have` `FR-01..03` test cases `PASS`; `0` Critical and `0` Major defects open; formal sign-off by Retail PO, Compliance, and Ops Lead.

---

## 2. Bi-Directional Requirements Traceability Matrix (RTM)

| Objective | BR ID | FR ID | UC / US ID | Mapped UAT Test Cases (`TC-xx`) |
| :-: | :-: | :-: | :-: | :--- |
| `OBJ-01` | `BR-02` | `FR-01` | `UC-01`, `US-01` | `TC-01` (Happy), `TC-02` (Negative Lockout) |
| `OBJ-01` | `BR-01` | `FR-02` | `UC-02`, `US-02` | `TC-03` (Happy STP), `TC-04` (Alternative Grey-Zone), `TC-05` (Boundary Age), `TC-06` (Concurrency) |
| `OBJ-01` | `BR-03` | `FR-03` | `UC-03`, `US-03` | `TC-07` (Happy 4-Eyes), `TC-08` (RBAC Self-Approval Block) |

---

## 3. 6-Category UAT Test Cases (`TC-01..08`)

| TC ID | Category | Linked IDs | Pre-Condition & Synthetic Data | Action Steps | Expected Result (UI + State + Audit) |
| :-: | :---: | :---: | :--- | :--- | :--- |
| `TC-01` | Happy Path | `FR-01`, `UC-01`, `BR-02` | New synthetic phone `0900000101` | Tap *Send OTP*, enter valid 6-digit OTP within `120s`. | Navigates to ID Capture; status = `PendingEKYC`. |
| `TC-02` | Negative | `FR-01`, `UC-01`, `BR-02` | OTP sent to `0900000102` | Submit wrong code `000000` 3 consecutive times. | Locked for `15 min` (`ERR_OTP_LOCKED`); 4th attempt rejected even with valid code. |
| `TC-03` | Happy Path | `FR-02`, `UC-02`, `BR-01` | `PendingEKYC`, DOB `1999-05-10`, mock OCR/Liveness `0.97` | Capture synthetic CCCD + Liveness and tap *Submit*. | STP `AutoApproved -> Active` in `< 3.0s`; Core `account_number` displayed. |
| `TC-04` | Alternative | `FR-02`, `UC-02` | `PendingEKYC`, mock OCR score `0.84` (grey-zone) | Submit eKYC application. | Status = `PendingOpsReview` (`202`); case appears in Ops Portal queue. |
| `TC-05` | Boundary (BVA) | `FR-02`, `UC-02`, `BR-01` | Test Card A (`17y 364d` old) vs. Card B (`exact 18y 0d` old) | Submit Card A, then Card B on separate phones. | Card A rejected (`422 ERR_UNDERAGE_BR01`); Card B accepted. |
| `TC-06` | Concurrency | `FR-02`, `UC-02` | Two parallel requests carrying identical `Idempotency-Key` | Fire simultaneous double-submit. | Exactly `1` application and `1` Core account created; zero duplicate CIFs. |
| `TC-07` | Happy Path | `FR-03`, `UC-03`, `BR-03` | Case from `TC-04` in `PendingOpsReview` | `maker_uat_01` clicks *Verify*; `checker_uat_02` clicks *Approve*. | Status = `Active`; `audit_log` records both distinct staff IDs. |
| `TC-08` | RBAC / SoD | `FR-03`, `UC-03`, `BR-03` | Escalated case verified by `dual_role_uat_03` | Same user `dual_role_uat_03` clicks *Approve*. | Blocked `403 ERR_SOD_SELF_APPROVAL`; state remains `UnderVerification`. |

---

## 4. UAT Sign-Off Approval

| Role | Stakeholder Name | Decision | Date |
| :--- | :--- | :---: | :---: |
| Product Owner (Retail Digital) | Nguyen Minh Anh | `APPROVED` | `2026-06-10` |
| Compliance & Risk Officer | Tran Hoang Nam | `APPROVED` | `2026-06-10` |
| Operations Portal Lead | Le Thu Ha | `APPROVED` | `2026-06-10` |
