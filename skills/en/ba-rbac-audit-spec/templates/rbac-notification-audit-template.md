# RBAC/ABAC PERMISSION, SoD, NOTIFICATION & AUDIT LOG SPECIFICATION

- **Project / Module:** `<System / Portal Name>`
- **Document ID & Version:** `SEC-RBAC-<MODULE>-v1.0`
- **Date:** `<YYYY-MM-DD>`
- **Author (ITBA):** `<Author Name>`
- **Upstream Baseline:** `<BRD / SRS Document ID>`

---

## 1. Role Catalog & Data Isolation Overview
- `CUSTOMER`: Authenticated end user (`SELF_ONLY` record ownership).
- `OPS_MAKER`: Back-office analyst initiating operational or financial requests (`Create/Update`, never `Approve`).
- `OPS_CHECKER`: Back-office supervisor authorizing Maker requests (`Approve`, never `Create/Update`).
- `AUDITOR`: Compliance/Internal Audit read-only reviewer.
- `IAM_ADMIN`: Technical administrator managing system roles (no financial approval privileges).

---

## 2. RBAC & ABAC Permission Matrix

| Role | Resource | Create / Initiate | Read | Update | Delete | Approve / Authorize | Export | ABAC Data Scope |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| `CUSTOMER` | Own Account & Orders | Yes | Yes | Yes | No | No | No | `owner_id == jwt.sub` |
| `OPS_MAKER` | Financial Refund / Adjustment | Yes | Yes (Masked PII) | Yes | No | No | No | `branch_id IN actor.branches` |
| `OPS_CHECKER` | Financial Refund / Adjustment | No | Yes (Masked PII) | No | No | Yes | No | `branch_id IN actor.branches` & `maker_id != actor.user_id` |
| `AUDITOR` | Audit Trail & Ledger Reports | No | Yes (Masked PII) | No | No | No | Yes | Global read-only (`<= 10,000 rows`, watermarked) |
| `IAM_ADMIN` | Role & Policy Configuration | Yes | Yes | Yes | No | No | No | IAM policy namespace only (4-Eyes Security Checker required) |

---

## 3. Segregation of Duties (`SoD` / 4-Eyes Maker–Checker) Rules
- **`SOD-01` (Static Role Separation):** No human operational role holds both `Create / Initiate = Yes` and `Approve / Authorize = Yes` on financial, KYC, or role-grant resources.
- **`SOD-02` (Dynamic Instance Check):** Server enforces `approver_user_id != maker_user_id` (`HTTP 403 SOD_VIOLATION`) even if user roles change over time.
- **`SOD-03` (Approval Expiry & Reason):** Pending requests expire after `24 hours`; `REJECT` actions require a mandatory reason (`>= 10` chars).

---

## 4. Multi-Channel Notification Matrix (`EVT-xx`)

| Event ID | Trigger Condition | Recipient | Priority | Primary Channel | Fallback Channel | Template Variables & Masking Rule |
| :-: | :--- | :--- | :---: | :--- | :--- | :--- |
| `EVT-01` | Step-Up OTP Requested | Customer | `P0_SECURITY` | `ZNS` (`8s` SLA) | `SMS Brandname` | `{{otp_code}}`, `{{ttl_sec}}` (redact `otp_code` from logs) |
| `EVT-02` | Refund Approved & Disbursed | Customer | `P1_TRANSACTIONAL` | `Push` + `In-App` | `Email` | `{{amount_vnd}}`, `{{masked_account}}`, `{{tx_ref}}` |
| `EVT-03` | High-Value Refund Pending Approval | `OPS_CHECKER` | `P2_OPS` | `In-App` + Webhook | `Email` | `{{request_id}}`, `{{maker_id}}`, `{{amount_vnd}}` |

---

## 5. Immutable Audit Trail Schema & PII Masking Policy
- **Retention & Immutability:** Append-only hot audit partition (`90 days`, `UPDATE/DELETE` revoked) archived to **WORM Object Lock (`10 years` retention)**.
- **PII Masking Rule:** Mask National ID (`********1234`), Phone (`+8490****567`), Card PAN (`4111 **** **** 1234`), and completely redact secrets/OTPs (`[REDACTED]`) inside `before`/`after` diffs; log `PII_REVEAL` and `EXPORT` events explicitly.

```json
{
  "audit_id": "01938500-0000-7000-8000-000000000001",
  "occurred_at": "2026-12-01T11:00:00Z",
  "actor": { "user_id": "usr_checker_01", "role": "OPS_CHECKER", "ip": "10.10.1.25" },
  "sod_context": { "maker_user_id": "usr_maker_02", "checker_user_id": "usr_checker_01" },
  "action": "REFUND_REQUEST_APPROVE",
  "resource": { "type": "refund_request", "id": "rfd_90012" },
  "diff": {
    "before": { "status": "PENDING_CHECKER", "account_masked": "******8899" },
    "after": { "status": "APPROVED", "account_masked": "******8899" }
  }
}
```
