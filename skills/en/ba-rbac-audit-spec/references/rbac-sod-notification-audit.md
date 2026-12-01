# Engineering Rules: RBAC/ABAC, 4-Eyes SoD, Notification Cascades & WORM Audit Logs

This reference equips ITBAs to specify airtight access control, internal fraud prevention, omnichannel alerting, and regulatory audit trails for enterprise systems.

---

## 1. Hybrid RBAC + ABAC Access Control Model

Pure Role-Based Access Control (`RBAC`) answers *"What action can this role perform?"* (`kyc:approve`), while Attribute-Based Access Control (`ABAC`) answers *"On WHICH specific records, under WHAT context?"* (`record.branch_id == actor.branch_id AND amount <= actor.approval_limit`).

### Mandatory Matrix Dimensions
1. **6 Standard Action Columns:**
   - `Create / Initiate` (`Maker` draft or submission)
   - `Read` (distinguish **Masked Read** `********1234` vs. **Audited PII Reveal**)
   - `Update` (modify non-finalized records)
   - `Delete` (logical soft-delete / cancel draft only; physical hard-delete prohibited on business records)
   - `Approve / Authorize` (`Checker` release, reject, or return-to-maker)
   - `Export` (CSV/Excel/PDF batch extraction — always gated separately from `Read`!)
2. **ABAC Scope Predicates:**
   - `SELF_ONLY`: Customer accesses strictly `customer_id == jwt.sub`.
   - `BRANCH_SCOPE`: Branch Teller/Manager accesses `record.branch_code IN actor.assigned_branches`.
   - `TENANT_SCOPE`: B2B SaaS user isolated by `record.tenant_id == jwt.tenant_id` (enforced via PostgreSQL Row-Level Security or mandatory repository filter).
   - `VALUE_TIER_SCOPE`: Junior Checker approves `<= 50,000,000 VND`; Senior Checker approves `> 50,000,000 VND`.

---

## 2. Segregation of Duties (`SoD` / 4-Eyes Maker–Checker)

### 2.1. Sensitive Actions Requiring Mandatory 4-Eyes Approval
- Manual KYC/KYB identity override or AML false-positive clearance.
- Manual refund, chargeback, ledger adjustment, or fee waiver.
- Credit limit / daily transaction cap increase or account unfreeze.
- Role assignment, permission policy modification (`IAM Admin` changes), or production fee/interest table updates.

### 2.2. Dual-Layer SoD Enforcement
1. **Static SoD (Design-Time Matrix):** Separate `OPS_MAKER` (`Create/Update = Yes`, `Approve = No`) and `OPS_CHECKER` (`Create/Update = No`, `Approve = Yes`). `IT_SYSADMIN` manages infrastructure/SSO health (`Approve = No` on business/financial objects).
2. **Dynamic SoD (Runtime Invariant):**
   ```sql
   CHECK (checker_user_id IS NULL OR checker_user_id <> maker_user_id)
   ```
   Even if an employee changes roles mid-week or holds an emergency composite profile, the backend API MUST reject (`HTTP 403 SOD_SELF_APPROVAL_FORBIDDEN`) any attempt where `actor.user_id == approval_request.maker_user_id`.
3. **Approval Request State Machine:**
   - `PENDING_CHECKER` → `APPROVED` (executes target side-effect atomically)
   - `PENDING_CHECKER` → `REJECTED` (mandatory `rejection_reason` min `10` chars)
   - `PENDING_CHECKER` → `EXPIRED` (auto-expired by cron after `24h/48h` SLA if unacted)

---

## 3. Multi-Channel Notification Matrix (`EVT-xx`)

Every operational or customer-facing state transition should map deterministically to an `EVT-xx` specification:

| Priority Class | Delivery Latency SLA | Typical Channel Cascade | Quiet Hours Policy | Retry & Deduplication |
| :--- | :--- | :--- | :--- | :--- |
| **`P0_SECURITY_OTP`** | `< 5 seconds` (`p95`) | `SMS Brandname` or `ZNS` → fallback `SMS` within `8s` | **Bypass** quiet hours (24/7) | Dedup by `otp_session_id`; expire message if `> 90s` old (stale OTP useless) |
| **`P1_TRANSACTIONAL`** | `< 15 seconds` (`p95`) | `Push` + `In-App` → fallback `ZNS` / `Email` | **Bypass** quiet hours (24/7) | Idempotent `event_id`; `3` retries (`5s, 30s, 2m`) |
| **`P2_OPS_WORKFLOW`** | `< 60 seconds` (`p95`) | `In-App Bell` + `Ops Slack/Webhook` + `Email` | Respect shift routing | Escalate to Team Lead if `PENDING_CHECKER > 2h` |
| **`P3_PROMO_REMINDER`** | `< 15 minutes` | `Push` / `Email` | **Enforce** quiet hours (`21:00–08:00` local) | Respect user opt-out consent (`BR-PRIVACY`) |

**Security Rule for Templates:** Never interpolate raw OTPs into shared ops logs, and never place full card numbers, Citizen IDs, or exact balances inside lock-screen Push Notification body strings without masking (`****1234`).

---

## 4. Immutable WORM Audit Trail Specification

### 4.1. Mandatory Audit Events
- All `CREATE`, `UPDATE`, `DELETE`, `APPROVE`, `REJECT` mutations on business and IAM entities.
- Security & Authentication events: login success/failure, MFA lockouts, privilege denied (`403`), session revocation.
- **High-Sensitivity Read Events:** Clicking *"Unmask PII"* on Citizen ID/Phone (`PII_REVEAL`) and executing bulk data `EXPORT` (record filter parameters + row count).

### 4.2. PII Masking & Hash-Chaining Rules
- **Masking Before Persistence:**
  - `id_number`: `"079095001234"` → `"********1234"` + `id_number_sha256` (for forensic lookup without plaintext exposure).
  - `phone`: `"+84901234567"` → `"+8490****567"`.
  - `pin / password / otp / token`: Strip completely (`"[REDACTED]"`).
- **Tamper-Evident WORM Storage:**
  - Store hot audit query index (`90 days`) in append-only database partition (`REVOKE UPDATE, DELETE, TRUNCATE ON audit_logs FROM app_user`).
  - Stream archive (`5–10 years` per SBV Circular / PCI-DSS / SOX) to Object Storage with **S3 Object Lock (`COMPLIANCE` WORM mode)** and SHA-256 chain digest (`prev_record_hash` + `payload_hash`).
