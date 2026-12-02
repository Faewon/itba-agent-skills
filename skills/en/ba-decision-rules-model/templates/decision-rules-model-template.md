# Business Rules, DMN Decision Model & Data Flow Specification

- **Project Name:** `<Project Name>`
- **Version:** `v1.0`

---

## 1. Business Rules Catalog (BABOK 10.9 — Definitional vs. Behavioural)

| Rule ID | Rule Type | Rule Statement | Enforcement Point |
| :-: | :---: | :--- | :--- |
| `BR-01` | Definitional | **Applicant Age** is defined as complete calendar years elapsed between Date of Birth and UTC Submission Date. | Core Calculation Engine |
| `BR-02` | Behavioural | Any applicant with **Applicant Age < 18** or **Sanctions Match = True** must be rejected automatically (`ERR_ELIGIBILITY`). | `API-01` / `SYS-01` |

---

## 2. DMN Decision Table — `DMN-01`: eKYC Onboarding Routing (BABOK 10.17)

- **Hit Policy:** `First` (`Unique | First | Priority | Any | Collect | Rule Order`)

| Rule # | Input: Applicant Age | Input: Sanctions Hit | Input: Liveness Score | Output: Routing Decision | Output: Reason Code |
| :-: | :---: | :---: | :---: | :---: | :---: |
| `1` | `< 18` | `-` | `-` | `AUTO_REJECT` | `ERR_UNDERAGE_BR01` |
| `2` | `>= 18` | `True` | `-` | `AUTO_REJECT` | `ERR_SANCTIONS_HIT` |
| `3` | `>= 18` | `False` | `>= 0.85` | `AUTO_APPROVE` | `OK_STP` |
| `4` | `>= 18` | `False` | `[0.70 .. 0.84]` | `MANUAL_REVIEW` | `REV_GRAY_ZONE` |
| `5` | `>= 18` | `False` | `< 0.70` | `AUTO_REJECT` | `ERR_LIVENESS_LOW` |

---

## 3. Data Flow Diagram (DFD Level-0) & Concept Model (BABOK 10.11 & 10.13)
- **External Entities:** `Customer`, `External OCR/Liveness Vendor`, `Sanctions Registry`.
- **Processes:** `P1.0 Capture & Validate Application`, `P2.0 Execute DMN Routing`, `P3.0 Ops 4-Eyes Approval`.
- **Data Stores:** `D1 Customer Master`, `D2 Application Store`, `D3 Immutable Audit Log`.
- **Data Flows:** `Customer -> P1.0 (ID Images + Selfie)` -> `P1.0 -> Vendor (OCR Request)` -> `P2.0 -> D2 (Routed Application)` -> `P3.0 -> D3 (Audit Event)`.
