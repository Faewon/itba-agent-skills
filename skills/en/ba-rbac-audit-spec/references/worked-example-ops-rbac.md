# Worked Example: Digital Banking Back-Office eKYC Review & Account Limit Governance

This worked example demonstrates a complete RBAC/ABAC, 4-Eyes Maker–Checker SoD, Multi-Channel Notification (`EVT-xx`), and Immutable Audit Trail specification passing `validate_rbac_matrix.py`.

---

## 1. Scope & Role Catalog
- **System:** Digital Banking Back-Office (`Ops Portal`) & Customer Notification Hub
- **Roles Defined:**
  - `RETAIL_CUSTOMER`: Mobile App end user (`SELF_ONLY` scope).
  - `KYC_OPS_MAKER`: Back-office KYC Analyst reviewing flagged applications and proposing overrides.
  - `KYC_OPS_CHECKER`: Senior KYC Supervisor authorizing or rejecting Maker proposals (4-Eyes).
  - `AML_OFFICER`: Compliance specialist investigating `COMPLIANCE_HOLD` sanctions hits.
  - `INTERNAL_AUDITOR`: Read-only compliance & audit inspector.
  - `IAM_SYSADMIN`: Infrastructure & role-binding administrator (zero customer financial approval power).

---

## 2. RBAC & ABAC Permission Matrix

| Role | Resource | Create / Initiate | Read | Update | Delete | Approve / Authorize | Export | ABAC Data Scope |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| `RETAIL_CUSTOMER` | Own eKYC Application | Yes | Yes | Yes | No | No | No | `customer_id == jwt.sub` (`DRAFT/RESUBMIT` only) |
| `KYC_OPS_MAKER` | Manual eKYC Review Case | Yes | Yes (Masked PII) | Yes | No | No | No | Assigned regional queue (`branch_region IN actor.regions`) |
| `KYC_OPS_CHECKER` | Manual eKYC Review Case | No | Yes (Masked PII) | No | No | Yes | No | Assigned regional queue; `maker_id != actor.user_id` |
| `KYC_OPS_MAKER` | Daily Limit Override (Financial) | Yes | Yes | No | No | No | No | `proposed_limit <= 500,000,000 VND` |
| `KYC_OPS_CHECKER` | Daily Limit Override (Financial) | No | Yes | No | No | Yes | No | `proposed_limit <= 500,000,000 VND` & `maker_id != actor.user_id` |
| `AML_OFFICER` | AML Watchlist Hit Case | No | Yes (Audited Unmask) | Yes | No | Yes | Yes | `status = COMPLIANCE_HOLD`; `SOD_OVERRIDE: Dual-AML Checker required only on clearance > Tier-2` |
| `INTERNAL_AUDITOR` | Audit Logs & KYC Archive | No | Yes (Masked PII) | No | No | No | Yes | Global read-only; max `10,000 rows/export` watermarked |
| `IAM_SYSADMIN` | Role & Permission Bindings | Yes | Yes | Yes | No | No | No | IAM configuration only; requires Security Officer Checker approval |

---

## 3. Segregation of Duties (`SoD` / 4-Eyes Maker–Checker) Rules

1. **`SOD-01` (Manual eKYC Approval & Limit Override):**
   - `KYC_OPS_MAKER` submits recommendation (`APPROVE_PROPOSED` or `REJECT_PROPOSED`) with mandatory evidence note (`>= 15` chars).
   - `KYC_OPS_CHECKER` reviews side-by-side ID images, Liveness score, and Maker rationale to execute final `APPROVE` or `REJECT`.
   - **Dynamic SoD Invariant:** Backend enforces `request.maker_user_id != current_checker.user_id` (`HTTP 403 EKYC_SOD_VIOLATION`).
2. **`SOD-02` (Privileged IAM Role Assignment):**
   - `IAM_SYSADMIN` initiates staff role binding; `SECURITY_CHECKER` must authorize before permissions activate. `IAM_SYSADMIN` has zero `Read/Approve` access to customer ledger balances.
3. **`SOD-03` (SLA & Auto-Expiry):**
   - Unapproved `Daily Limit Override` requests expire automatically after `24 hours` (`CRON-03`), requiring fresh Maker initiation.

---

## 4. Multi-Channel Notification Matrix (`EVT-xx`)

| Event ID | Trigger Event | Recipient | Priority | Primary Channel | Fallback Channel | Template Variables & Masking |
| :-: | :--- | :--- | :---: | :--- | :--- | :--- |
| `EVT-01` | Onboarding OTP Issued | Customer | `P0_SECURITY` | Zalo `ZNS` (`8s` ack) | `SMS Brandname` | `{{otp_code}}`, `{{ttl_seconds}}` (never log `otp_code` in plaintext) |
| `EVT-02` | Tier-2 eKYC Account Activated | Customer | `P1_TRANSACTIONAL` | `Push` + `In-App` | `ZNS` → `Email` | `{{customer_name}}`, `{{masked_account_no}}`, `{{activated_at}}` |
| `EVT-03` | Limit Override Pending Checker | `KYC_OPS_CHECKER` Pool | `P2_OPS` | `In-App` + Ops Webhook | Corporate `Email` | `{{case_id}}`, `{{maker_id}}`, `{{proposed_limit_vnd}}`, `{{sla_deadline}}` |
| `EVT-09` | AML Sanctions Match Held | `AML_OFFICER` Group | `P0_SECURITY` | Ops PagerDuty + `In-App` | Corporate `Email` | `{{case_id}}`, `{{match_score}}` (**Zero notification to applicant — anti-tipping-off rule**) |

---

## 5. Immutable Audit Trail Schema & PII Masking Policy

- **Storage & Retention Policy:** Hot searchable PostgreSQL partition (`90 days`, `INSERT`-only DB role) + real-time streaming to **S3 Object Lock (`COMPLIANCE` WORM mode, `10-year` statutory retention per banking regulations)**.
- **PII Masking Enforcement:** Citizen ID (`id_number`), phone number, residential street, and bank card PANs MUST be masked (`********1234`) before serialization into `before` / `after` JSON payloads.

```json
{
  "audit_id": "019384e2-7c90-7b12-9a44-8f012c34d567",
  "occurred_at": "2026-12-01T10:42:19.412Z",
  "service": "ekyc-ops-service",
  "action": "KYC_MANUAL_REVIEW_APPROVE",
  "outcome": "SUCCESS",
  "actor": {
    "user_id": "usr_checker_0892",
    "role": "KYC_OPS_CHECKER",
    "branch_region": "VN-SOUTH",
    "session_id": "sess_991a02f"
  },
  "sod_context": {
    "approval_request_id": "apr_55019",
    "maker_user_id": "usr_maker_0314",
    "checker_user_id": "usr_checker_0892",
    "reason": "Verified chip hologram and clear facial match on manual inspection"
  },
  "network": {
    "client_ip": "10.42.18.91",
    "user_agent": "Mozilla/5.0 (OpsPortal/3.2)",
    "trace_id": "4bf92f3577b34da6a3ce929d0e0e4736"
  },
  "resource": {
    "type": "kyc_application",
    "id": "kyc_019384a0-1122-7000-8000-000000000101"
  },
  "diff": {
    "before": {
      "status": "MANUAL_REVIEW",
      "id_number_masked": "********1234",
      "phone_masked": "+8490****567",
      "daily_limit_vnd": 0
    },
    "after": {
      "status": "APPROVED_TIER_2",
      "id_number_masked": "********1234",
      "phone_masked": "+8490****567",
      "daily_limit_vnd": 100000000
    }
  },
  "integrity": {
    "prev_hash": "sha256:9f86d081884c7d659a2feaa0c55ad015a3bf4f1b2b0b822cd15d6c15b0f00a08",
    "record_hash": "sha256:4e07408562bedb8b60ce05c1decfe3ad16b72230967de01f640b7e4729b49fce"
  }
}
```
