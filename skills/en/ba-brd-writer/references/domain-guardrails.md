# Domain Guardrails & Compliance Checklist (for BRDs)

Proactively cross-check domain-specific risks when drafting BRDs so critical Business Rules (`BR`), NFRs, and compliance controls are never overlooked.

---

## 1. Banking / FinTech (eKYC, E-Wallets, Payments, Lending)
- **Identity & Compliance:**
  - Reject workflows where staff collect KYC/ID photos via external chat apps to upload on behalf of customers (violates **Security** and **Data Integrity**).
  - Require Liveness detection (anti-spoofing) and immutable **Audit Logs** (actor, action, timestamp, IP/Device ID).
  - Encrypt all **PII** (National ID, phone, address) in transit (`TLS 1.3`) and at rest (`AES-256`).
- **Transactional Integrity:**
  - Mandate `Idempotency Key` on all payment, disbursement, or onboarding submission APIs to prevent duplicate execution on retries.
  - Enforce **Maker–Checker (4-eyes)** approval on Ops Portal for credit limit overrides, account unfreezing, or high-value refunds.
  - Explicitly define **Timeout & Retry** behavior for external integrations (OCR, Core Banking, Payment Gateways).

## 2. SaaS / B2B Enterprise (HRM, CRM, ERP)
- **RBAC & Multi-Tenancy:**
  - Define role-based permission matrices (`Admin / Manager / Staff / Auditor`) and strict tenant data isolation.
- **Data Lifecycle:**
  - Specify bulk Import/Export limits (Excel/CSV, row-level error reporting) and **Soft Delete** policies to preserve audit/accounting trails.

## 3. Healthcare (Clinic Booking, EHR)
- **Medical Privacy:** Restrict clinical records to assigned doctors and patients; separate Receptionist permissions (scheduling only) from Doctor permissions (medical records).
- **Slot Concurrency:** Enforce temporary slot locking (5–10 minutes) to prevent double-booking when two patients select the same doctor and time slot simultaneously.
