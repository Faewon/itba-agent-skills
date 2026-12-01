# 5-DIMENSION GAP ANALYSIS & OBJECT-ORIENTED ANALYSIS (OOA)

- **Project Name:** `<Project Name>`
- **Version:** `v1.0 (Draft)`
- **Date:** `<YYYY-MM-DD>`
- **Prepared By (BA):** `<BA Name>`

---

## 1. 5-Dimension GAP Analysis Matrix (`GAP-01..`)

> **Guardrail:** Cover all 5 dimensions (`Process`, `System / Features`, `Data`, `Integration`, `People & Operations`). State *what is missing or broken* inside `Identified Gap`—never jump straight to the technical fix until `Proposed Action / Solution`.

| GAP ID | Dimension | Current State (As-Is) | Target State (To-Be) | Identified Gap | Proposed Action / Solution |
| :-: | :--- | :--- | :--- | :--- | :--- |
| `GAP-01` | **Process** | Manual multi-step intake and paper/email handoffs `[TO BE CONFIRMED]` | End-to-end digital submission with automated routing and Maker–Checker exception review | No standardized digital workflow or rejection-reason loop between intake and back-office approval | Design streamlined To-Be workflow with standardized rejection codes and SLA timers |
| `GAP-02` | **System / Features** | Staff track cases via spreadsheets; no self-service status view `[TO BE CONFIRMED]` | Dedicated Customer App/Web self-service + internal Ops Portal (*Verify → Approve*) | Lack of both customer self-service channel and RBAC-controlled Ops Portal | Build Customer submission/tracking module and Ops Portal verification queue |
| `GAP-03` | **Data** | Unstructured files, duplicate customer entries, unencrypted PII `[TO BE CONFIRMED]` | Normalized relational schema, deduplicated master records, encrypted PII (`AES-256`) | No canonical data schema, uniqueness constraints, or historical data migration rules | Define normalized domain schema, field-level PII encryption, and data cleansing/migration plan |
| `GAP-04` | **Integration** | Siloed internal systems requiring manual CSV re-entry `[TO BE CONFIRMED]` | Real-time API integration with Core System, Identity/OCR, and Notification Gateway | Missing real-time APIs, idempotency protection, and timeout/retry fallback logic | Specify REST API contracts with `Idempotency Key`, timeout thresholds, and retry queues |
| `GAP-05` | **People & Operations (Training)** | Informal approvals without four-eyes separation or SOPs `[TO BE CONFIRMED]` | Enforced Maker–Checker (`Verifier` vs. `Approver`) roles, SOPs, and trained Ops team | Ops staff lack separated RBAC roles, updated SOPs, and UAT/rollout training | Establish RBAC matrix, publish Ops Portal SOPs, and conduct pre-Go-live hands-on training |

---

## 2. 5-Step Object-Oriented Analysis (OOA)

### 2.1. External Actors (Humans & External Systems)

> **Actor vs. Object Rule:** Entities that trigger or interact with the system from outside—without having their internal lifecycle managed in this system's database—belong strictly in **Actors**, not Domain Objects.

| Actor ID | Actor Name | Actor Type | Primary Interaction / System Trigger |
| :-: | :--- | :---: | :--- |
| `ACT-01` | Customer / Applicant | Human | Registers, submits requests, uploads documents, tracks status on Customer App/Web |
| `ACT-02` | Ops Verifier (Maker) | Human | Searches pending cases and performs first-level verification on Ops Portal |
| `ACT-03` | Ops Approver (Checker) | Human | Approves or rejects verified cases (4-eyes control) on Ops Portal |
| `ACT-04` | External Core / Gateway System | External System | Processes external verification/provisioning via API callbacks |

### 2.2. Domain Objects Table (Persistent In-Scope Entities)

> **Filtering Rule:** Every Domain Object below MUST store persistent state inside this system (`Object = Attributes + Methods`). Never list individual fields (e.g., *Phone Number*) or the system name itself (e.g., *Mobile App*) as Objects.

| Object | Attributes (Persistent Data) | Methods / Behaviors (State Transitions) | Relationships (`1-1` / `1-N` / `N-M`) | Related Actors |
| :--- | :--- | :--- | :--- | :--- |
| `Customer` | `customer_id`, `full_name`, `phone`, `national_id`, `email`, `status`, `created_at` | `register()`, `verifyOTP()`, `updateProfile()`, `suspend()` | `1–N` with `ServiceRequest` | `ACT-01`, `ACT-02` |
| `ServiceRequest` | `request_id`, `customer_id`, `status`, `submitted_at`, `verified_by`, `approved_by`, `reject_reason_code` | `createDraft()`, `submit()`, `verify()`, `approve()`, `reject()`, `cancel()` | `N–1` with `Customer`; `1–N` with `AttachmentDocument`; `1–N` with `AuditLogEntry` | `ACT-01`, `ACT-02`, `ACT-03`, `ACT-04` |
| `AttachmentDocument` | `doc_id`, `request_id`, `doc_type`, `storage_uri`, `checksum`, `verification_score` | `upload()`, `validateFormat()`, `extractMetadata()`, `archive()` | `N–1` with `ServiceRequest` | `ACT-01`, `ACT-04` |
| `AuditLogEntry` | `log_id`, `entity_type`, `entity_id`, `actor_id`, `action`, `ip_address`, `created_at` | `recordEvent()`, `exportAuditTrail()` | `N–1` with `ServiceRequest` | `ACT-02`, `ACT-03` |

### 2.3. Candidate System Functions (`FR-xx` / `UC-xx` Mapping)

| Candidate ID | Channel | Function / Use Case Name | Triggering Actor | Mapped Object & Method |
| :-: | :---: | :--- | :---: | :--- |
| `UC-01` | Customer App | Submit Service Request & Documents | `ACT-01` | `ServiceRequest.submit()`, `AttachmentDocument.upload()` |
| `UC-02` | Ops Portal | Verify Pending Request (Maker) | `ACT-02` | `ServiceRequest.verify()`, `AuditLogEntry.recordEvent()` |
| `UC-03` | Ops Portal | Approve / Reject Request (Checker) | `ACT-03` | `ServiceRequest.approve()`, `ServiceRequest.reject()` |

### 2.4. Actor vs. Object Quality Gate Checklist
- [x] Every row in **2.2 Domain Objects** persists state in this system's database and defines both **Attributes** and **Methods**.
- [x] Attributes (*Full Name, Phone, Status*) are nested inside parent Objects—not promoted to standalone Objects.
- [x] System boundaries (*Customer App, Ops Portal*) and external vendors are excluded from Domain Objects.

---

## 3. Open Questions (`[TO BE CONFIRMED]`)

| ID | Unresolved GAP / Domain Question | Target Stakeholder |
| :-: | :--- | :--- |
| `OQ-01` | `[TO BE CONFIRMED]` Confirm historical data volume and cutover strategy for migrating legacy records into `Customer` and `ServiceRequest`. | IT Lead / Product Owner |
| `OQ-02` | `[TO BE CONFIRMED]` Confirm whether `Ops Verifier` and `Ops Approver` can ever be the same user for low-risk cases or if strict 4-eyes separation applies to 100% of cases. | Compliance / Ops Lead |
