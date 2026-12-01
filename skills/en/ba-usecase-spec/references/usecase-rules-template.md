# Reference: Use Case Relationships & 13-Field Specification Rules

## 1. Core UML & ITBA Distinctions (Must Never Mix)

| Pair | Exact Definition | Concrete Example |
| :--- | :--- | :--- |
| **`Trigger` vs. `Pre-Condition`** | **Trigger** = the exact event or action that initiates the Use Case (including a scheduled Cron/Batch job). **Pre-Condition** = system/actor state that must already be true beforehand. | *Trigger:* User taps "Transfer Money" (or `00:00 Daily Settlement Cron`). *Pre-Condition:* User authenticated, account `Active`, SmartOTP enrolled. |
| **`Alternative Flow` (`4a`) vs. `Exception Flow` (`E1`)** | **Alternative Flow** = valid non-default branch that **still achieves the success post-condition**. **Exception Flow** = error/validation/timeout branch that aborts, blocks, or fails the happy path. | *Alternative (`1a`):* Scan VietQR instead of typing account number. *Exception (`E2`):* Insufficient balance, OTP expired, upstream timeout. |
| **`<<include>>` vs. `<<extend>>` vs. Generalization (`--|>`)** | **`<<include>>`** = mandatory shared sub-behavior always executed (`Base ..> Sub`). **`<<extend>>`** = optional/conditional behavior (`Ext ..> Base` — arrow points **toward Base**!). **Generalization** = pick 1 of N specialized variants (`Child --|> Parent`). | *Include:* Transfer → Verify Step-Up OTP. *Extend:* Save Beneficiary → Transfer. *Generalization:* Transfer by QR / Transfer by Account → Transfer. |

## 2. The 13 Mandatory Use Case Specification Fields

Every production `UC-xx` specification (see [templates/usecase-spec-template.md](../templates/usecase-spec-template.md)) must cover:
1. **Use Case ID** (`UC-01`, `UC-02`...)
2. **Use Case Name** (Strong Verb + Business Object, e.g., *Execute Domestic Instant Fund Transfer*)
3. **Priority & Frequency** (MoSCoW priority + expected volume)
4. **Linked Requirements** (`FR-xx`, `BR-xx`, `NFR-xx`)
5. **Brief Description** (1–2 sentence executive summary)
6. **Primary Actor** (Initiator receiving business value — placed on the left of the diagram)
7. **Secondary Actor(s)** (External systems/services invoked — placed on the right with `<<Secondary>>`)
8. **Trigger** (Initiating UI action, webhook, or scheduled timer)
9. **Pre-Condition** (Required prior state, including authentication/role permissions)
10. **Post-Condition** (**Success Guarantee** + **Minimal Failure Guarantee**)
11. **Main Flow (Happy Path)** (Numbered `1..N` ping-pong dialog between Actor and System)
12. **Alternative Flows (`1a`, `4a`...)** (Keyed to Main Flow step numbers, stating exact rejoin step)
13. **Exception Flows (`E1`, `E2`...)** (Keyed to Main Flow step numbers, stating error message, rollback/lockout behavior, and termination/retry state)

## 3. Worked PlantUML Use Case Skeleton (eKYC Onboarding)

```plantuml
@startuml
left to right direction
skinparam packageStyle rectangle

actor "Applicant" as Cust
actor "eKYC OCR & Liveness API" as EKYC <<Secondary>>

rectangle "Digital Banking Onboarding" {
  usecase "UC-01: Submit eKYC\nApplication" as UC01
  usecase "Verify Mobile OTP" as UC_OTP
  usecase "Apply Referral Code" as UC_REF
}

Cust --> UC01
UC01 ..> UC_OTP : <<include>>
UC_REF ..> UC01 : <<extend>>
UC01 --> EKYC
@enduml
```

## 4. Automated Validation Command

Validate both the Markdown specification and the PlantUML Use Case diagram:

```bash
python3 ./scripts/validate_usecase_spec.py ./templates/usecase-spec-template.md ./templates/usecase-diagram-template.puml
```
