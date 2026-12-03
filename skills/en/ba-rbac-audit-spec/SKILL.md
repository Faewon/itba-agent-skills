---
name: ba-rbac-audit-spec
description: >-
  Specify enterprise Access Control (RBAC/ABAC Permission Matrices across C/R/U/D/Approve/Export
  and Tenant/Branch scopes), Segregation of Duties (SoD / 4-Eyes Maker-Checker governance),
  Multi-Channel Notification Matrices (EVT-xx across Push, ZNS, SMS, Email, In-App with
  fallback), and Immutable WORM Audit Trail JSON Schemas with PII masking. Trigger when users
  ask for "RBAC matrix", "permission matrix", "Maker-Checker", "Segregation of Duties",
  "notification matrix", "audit log spec", or operational security governance.
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: \"1.1.0\"
  category: technical-design
  sdlc_phase: phase-4-technical-design
---

# BA RBAC, SoD, Notification & Audit Trail Specification Architect

## Purpose & Context
Defines the operational governance backbone of Banking, FinTech, SaaS, and E-Commerce platforms across four tightly coupled cross-cutting specifications:
1. **RBAC + ABAC Permission Matrix** (`Role × Resource × C/R/U/D/Approve/Export × Tenant/Branch Scope`).
2. **Segregation of Duties (`SoD` / 4-Eyes Maker–Checker)** preventing internal fraud and unilateral privilege escalation.
3. **Multi-Channel Notification Matrix (`EVT-xx`)** orchestrating Push, Zalo ZNS, SMS, Email, and In-App alerts with failover cascades.
4. **Immutable Audit Trail JSON Schema** enforcing PII-masked `before`/`after` state diffs and 5–10 year WORM regulatory retention.

### When NOT to Use (Negative Routing)
- **High-level stakeholder mapping or project RACI matrices:** Route to `ba-stakeholder-scope` or `ba-brd-writer`.
- **UI wireframe layouts, input regex masks, or 5 screen states:** Route to `ba-screen-ui-spec`.
- **End-to-end business process swimlanes or statechart transitions:** Route to `ba-bpmn-architect` or `ba-uml-state-activity`.
- **Physical 3NF database tables and Crow's Foot `.puml` diagrams:** Route to `ba-erd-data-model`.
- **REST/Webhook OpenAPI 3.1 endpoint contracts and sequence diagrams:** Route to `ba-api-integration-spec`.

## Input Discovery Gate
Before authoring governance specifications, check upstream BRD/SRS artifacts for:
1. **Organizational Role Hierarchy:** Customer tiers, Branch Staff, Ops Maker, Ops Checker, Compliance/AML Officer, Customer Support, System Admin, External/Internal Auditor.
2. **Data Isolation Model (ABAC):** Multi-tenant `tenant_id`, regional `branch_code`, record ownership (`created_by`), or VIP account confidentiality flags.
3. **High-Risk / Financial Actions:** Credit limit overrides, manual KYC approvals, refunds/reversals, account freeze/unfreeze, bulk PII exports, and role assignments.
4. **Notification Channels & Compliance Retention:** Contracted providers (APNs/FCM, Zalo ZNS, Brandname SMS, SES) and statutory audit retention period (5 years, 7 years, or 10 years per SBV/PCI-DSS/SOX).

**Zero-Hallucination Rule:** Never assume a role is allowed to self-approve financial changes, and never invent SMS/ZNS cost routing or legal retention periods. Use [templates/rbac-notification-audit-template.md](./templates/rbac-notification-audit-template.md) and flag unconfirmed thresholds or role mappings with `[TO BE CONFIRMED]`.

## Workflow

1. **Construct the RBAC + ABAC Permission Matrix:**
   - Start from [templates/rbac-notification-audit-template.md](./templates/rbac-notification-audit-template.md) and apply the least-privilege patterns in [references/rbac-sod-notification-audit.md](./references/rbac-sod-notification-audit.md).
   - Map every `Role × Protected Resource` row across **6 atomic actions** (`Create/Initiate`, `Read`, `Update`, `Delete`, `Approve/Authorize`, `Export`) plus an explicit **ABAC Data Scope** column (`Own Record`, `Assigned Branch`, `Assigned Tenant`, `Global Masked`, `Global Unmasked`).
   - Why: Pure RBAC without ABAC scope causes Broken Object Level Authorization (`BOLA / OWASP API1`), letting Branch A staff view or edit Branch B customer records.

2. **Enforce Segregation of Duties (`SoD` / 4-Eyes Maker–Checker):**
   - Audit every sensitive resource (manual KYC override, refund/payout, limit adjustment, fee waiver, role grant, parameter config):
     - **Static SoD (Role-Level):** `OPS_MAKER` holds `Create/Update = Yes` and `Approve = No`; `OPS_CHECKER` holds `Approve = Yes` and `Create/Update = No`.
     - **Dynamic SoD (Instance-Level):** Even if a supervisor holds dual roles across shifts, enforce runtime invariant `approver_user_id != maker_user_id` at the API/database layer!
   - Define Maker–Checker lifecycle states (`PENDING_APPROVAL`, `APPROVED`, `REJECTED`, `EXPIRED`, `CANCELLED_BY_MAKER`) and SLA escalation timers.

3. **Specify the Multi-Channel Notification Matrix (`EVT-xx`):**
   - For every business/security event (`EVT-01..`), define:
     - **Recipient & Priority:** `CRITICAL_OTP / SECURITY` (real-time `< 5s`, bypass marketing quiet hours) vs. `TRANSACTIONAL` vs. `OPERATIONAL`.
     - **Primary → Fallback Cascade:** e.g., `Push (FCM/APNs, 10s ack)` → `ZNS (15s delivery)` → `SMS Brandname` so OTPs and fraud alerts reach users reliably without overspending SMS budgets on non-critical alerts.
     - **Template Variables & Deduplication:** Explicit placeholder keys (`{{customer_name}}`, `{{masked_account}}`, `{{amount_vnd}}`) and `event_id` deduplication key.

4. **Define the Immutable Audit Trail JSON Schema & WORM Retention:**
   - Specify structured JSON audit events capturing `event_id`, `occurred_at` (UTC ISO-8601), `actor` (`user_id`, `role`, `session_id`), `network` (`client_ip`, `user_agent`, `device_id`), `action`, `resource`, `sod_context` (`maker_id`, `checker_id`, `reason`), and **PII-masked `before` / `after` snapshots**.
   - Mandate **Append-Only / WORM** storage (no `UPDATE`/`DELETE` privilege even for DBAs), cryptographic hash chaining or object-lock retention (`5–10 years`), and audit logging on sensitive `READ` / `EXPORT` / `PII_REVEAL` events. Reference [references/worked-example-ops-rbac.md](./references/worked-example-ops-rbac.md).

5. **Run Deterministic SoD & Governance Validation:**
   - Execute [scripts/validate_rbac_matrix.py](./scripts/validate_rbac_matrix.py) against the specification file to catch any role row combining `Create/Initiate` + `Approve/Authorize` on sensitive resources, missing `EVT-xx` fallback channels, or unmasked PII in audit logs.

- **Static Config / Schema (`assets/`):** [audit-log-schema.json](./assets/audit-log-schema.json) — JSON Schema for immutable WORM Audit Log & 4-eyes SoD rule.

## Anti-Patterns & Guardrails
- **NEVER grant a single human role both `Create/Initiate` AND `Approve/Authorize` on financial, KYC, or privilege-management resources** (violates 4-Eyes SoD).
- **NEVER grant `SYSTEM_ADMIN` unrestricted access to approve business payouts or view unmasked customer PII** without break-glass approval and security alerts.
- **NEVER omit `Export` from the RBAC matrix:** Bulk CSV/Excel export is the #1 insider data-exfiltration vector; restrict `Export` tightly, enforce row caps, watermark files, and write an audit event per export.
- **NEVER store raw passwords, PINs, OTPs, CVVs, or unmasked Citizen IDs inside Audit Log `before`/`after` JSON diffs:** Mask or HMAC-hash sensitive fields before writing to audit storage.
- **NEVER send PII or full account balances in lock-screen Push Notification titles:** Keep push previews generic and require authenticated app unlock for full details.

## Expected Deliverables
1. **RBAC/ABAC, SoD, Notification & Audit Specification** adhering to [templates/rbac-notification-audit-template.md](./templates/rbac-notification-audit-template.md) and passing [scripts/validate_rbac_matrix.py](./scripts/validate_rbac_matrix.py).
2. **SoD Exception / Break-Glass Register & `[TO BE CONFIRMED]` Governance Questions**.
3. **Downstream Handoff:**
   - UI button visibility, disabled tooltips & PII reveal modals → `ba-screen-ui-spec`
   - `401/403` enforcement, JWT claims & audit middleware → `ba-api-integration-spec`
   - `roles`, `permissions`, `approval_requests` & `audit_logs` tables → `ba-erd-data-model`
