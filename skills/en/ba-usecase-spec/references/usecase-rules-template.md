# Reference: Use Case Relationships & Specification Template

## 1. Core Distinctions (Must Never Mix)

| Pair | Definition | Concrete Example |
| :--- | :--- | :--- |
| **`Trigger` vs. `Pre-Condition`** | **Trigger** = event/action that starts the UC (including scheduled batch jobs). **Pre-Condition** = state that must already be true beforehand. | *Trigger:* Click "Transfer". *Pre-Condition:* User authenticated, account `Active`, balance > 0. |
| **`Alternative Flow` vs. `Exception Flow`** | **Alternative** = different path that **still succeeds**. **Exception** = error/failure path that aborts or retries. | *Alternative:* Scan QR instead of manual entry. *Exception:* Insufficient balance, OTP timeout. |
| **`<<include>>` vs. `<<extend>>` vs. Generalization** | **`<<include>>`** = always executed (`Base ..> Sub`). **`<<extend>>`** = optional/conditional (`Ext ..> Base`). **Generalization** = pick 1 of N (`Child --|> Parent`). | *Include:* Checkout → Calculate Tax. *Extend:* Apply Voucher → Checkout. *Generalization:* Pay by Card / Pay by QR → Pay. |

## 2. Standard Use Case Specification Template

```markdown
### UC-01: <Use Case Name>
- **Linked Requirements:** `FR-01`, `BR-01`
- **Primary Actor:** <Actor>
- **Secondary Actor(s):** <External System / None>
- **Trigger:** <Initiating event or action>
- **Pre-Condition:** <Required prior state>
- **Post-Condition (Success):** <State after happy path completes>

#### Main Flow (Happy Path)
1. Actor ...
2. System validates ...
3. System saves ... and displays confirmation.

#### Alternative Flow (Valid Non-Default Paths)
- **2a. <Condition>:** Actor chooses ... → System executes ... → Rejoins Main Flow at step 3.

#### Exception Flow (Error / Failure Paths)
- **2b. <Error condition>:** System displays error message `"..."` and keeps Actor on current screen (or terminates UC).
```

## 3. PlantUML Use Case Skeleton

```plantuml
@startuml
left to right direction
actor "Customer" as Cust
actor "eKYC Service" as EKYC <<Secondary>>

rectangle "Digital Banking Onboarding" {
  usecase "UC-01: Submit eKYC\nApplication" as UC01
  usecase "Verify OTP" as UC_OTP
  usecase "Apply Referral Code" as UC_REF
}

Cust --> UC01
UC01 ..> UC_OTP : <<include>>
UC_REF ..> UC01 : <<extend>>
UC01 --> EKYC
@enduml
```
