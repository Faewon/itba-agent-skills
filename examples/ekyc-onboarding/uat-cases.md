# UAT Test Suite & End-to-End RTM — Digital Bank eKYC Onboarding

- **Version:** `v1.0 (Sign-Off)`
- **Entry Criteria:** SIT 100% executed (`0` Critical/Blocker defects); mock SMS & OCR sandbox live.
- **Exit Criteria:** 100% `Must` `FR-xx` test cases `PASS`; `0` Critical & `0` Major open defects; Compliance & PO sign-off.

## 1. End-to-End Requirements Traceability Matrix (RTM)
| Objective | BR ID | FR ID | SYS ID | UC / US ID | UAT Test Cases (`TC-xx`) |
| :-: | :-: | :-: | :-: | :-: | :--- |
| `OBJ-01` | `BR-02` | `FR-01` | `SYS-01` | `UC-01`, `US-01` | `TC-01` (Happy), `TC-02` (Negative Lockout) |
| `OBJ-01` | `BR-01` | `FR-02` | `SYS-02` | `UC-02`, `US-02` | `TC-03` (Happy STP), `TC-04` (Boundary Age 17/18), `TC-05` (Concurrency Idempotency) |
| `OBJ-01` | `BR-03` | `FR-03` | `SYS-03` | `UC-03`, `US-03` | `TC-06` (Happy 4-Eyes), `TC-07` (RBAC Self-Approval Block) |

## 2. UAT Test Cases
| TC ID | Category | Linked FR / UC / BR | Pre-Condition & Test Data | Steps | Expected Result |
| :-: | :---: | :---: | :--- | :--- | :--- |
| `TC-01` | Happy Path | `FR-01`, `UC-01`, `BR-02` | Unregistered phone `0901234567` | Request OTP and submit valid 6-digit code within `120s`. | Status transitions `Draft -> PendingEKYC`. |
| `TC-02` | Negative | `FR-01`, `UC-01`, `BR-02` | Active OTP challenge | Enter wrong OTP 3 consecutive times. | Account creation locked for `15 minutes`; error `ERR_OTP_LOCKED`. |
| `TC-03` | Happy Path | `FR-02`, `UC-02`, `BR-01` | `PendingEKYC`, applicant age `24`, OCR/Liveness `0.97` | Capture Chip ID + Liveness and tap Submit. | STP `AutoApproved -> Active`; Core `account_number` provisioned in `< 3.0s`. |
| `TC-04` | Boundary (BVA) | `FR-02`, `UC-02`, `BR-01` | Two test IDs: DOB = `today - 18y + 1d` (`17y 364d`) vs. `today - 18y` (`18y 0d`) | Submit both applications. | `17y 364d` rejected (`422 ERR_UNDERAGE_BR01`); exact `18y 0d` accepted. |
| `TC-05` | Concurrency | `FR-02`, `UC-02` | Same `Idempotency-Key` sent in 2 parallel `POST` requests | Trigger simultaneous double-submit. | Exactly 1 `onboarding_application` and 1 `payment_account` created; duplicate returns cached response. |
| `TC-06` | Happy Path | `FR-03`, `UC-03`, `BR-03` | Case in `PendingOpsReview`; `verifier_01` and `approver_02` | `verifier_01` clicks Verify; `approver_02` clicks Approve. | Case moves `UnderVerification -> Approved -> Active`; immutable `audit_log` written. |
| `TC-07` | RBAC / SoD | `FR-03`, `UC-03`, `BR-03` | Case verified by `staff_01` (holds dual sandbox role test) | `staff_01` attempts to click Approve on same case. | Hard-blocked `403 ERR_SOD_SELF_APPROVAL`; case stays `UnderVerification`. |

## 3. UAT Sign-Off Approval
- **Product Owner:** Approved (Digital Banking Squad)
- **Compliance & Risk Lead:** Approved (4-Eyes SoD & PII Encryption verified)
- **QA / UAT Lead:** Approved (`7/7` Test Cases Ready)
