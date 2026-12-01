# Reference: PlantUML State & Activity Diagrams

## 1. State Transition Table Standard

Always pair a State Diagram with a structured **State Transition Table** so developers can map database `status` enum constraints, state transition guards, and side effects 1-to-1:

| From State | Event / Trigger | Guard (`[Condition]`) | System Action / Side Effect | To State |
| :--- | :--- | :--- | :--- | :--- |
| `[*]` | `submit_request` | `[payload_valid]` | Create record, emit audit event | `Pending` |
| `Pending` | `auto_checks_passed` | `[risk_score <= threshold]` | Assign reviewer queue | `UnderReview` |
| `Pending` | `cancel_request` | `[actor == applicant]` | Write cancellation audit log | `Cancelled` |
| `Pending` | `submission_timeout` | `[elapsed > 24h]` | Notify applicant of expiry | `Expired` |
| `UnderReview` | `request_additional_info` | `[retries < 3]` | Send clarification prompt | `Pending` |
| `UnderReview` | `approve_request` | `[maker_checker_passed]` | Provision entitlement | `Approved` |
| `UnderReview` | `reject_request` | `[rejection_reason_provided]` | Dispatch rejection reason | `Rejected` |
| `Approved / Rejected / Expired / Cancelled` | `close_or_archive` | — | Terminal lifecycle closure | `[*]` |

## 2. Validated State Diagram Pattern (eKYC Account Onboarding)

```plantuml
@startuml
hide empty description
[*] --> Draft : start_application
Draft --> PendingOTP : submit_phone [valid_msisdn]
Draft --> Cancelled : user_abandon
PendingOTP --> Draft : otp_expired [retries < 3]
PendingOTP --> Expired : otp_max_retries_or_timeout
PendingOTP --> PendingEKYC : verify_otp_ok
PendingEKYC --> AutoApproved : liveness_and_ocr_pass [score >= 0.90]
PendingEKYC --> PendingOpsReview : manual_review_flagged [0.70 <= score < 0.90]
PendingEKYC --> Rejected : watchlist_or_fraud_hit
PendingOpsReview --> Approved : ops_approve [maker_checker_ok]
PendingOpsReview --> Rejected : ops_reject [reason_selected]
PendingOpsReview --> Expired : review_sla_timeout [elapsed > 48h]
AutoApproved --> Active : activate_account
Approved --> Active : activate_account
Active --> Closed : close_account [zero_balance]
Closed --> [*]
Rejected --> [*]
Expired --> [*]
Cancelled --> [*]
@enduml
```

### State Modeling Rules
- **Single-Object Rule:** Name the exact entity being modeled (e.g., `OnboardingApplication`, `LoanContract`, `PaymentOrder`). Never combine `Order` states (`Paid`, `Refunded`) and `Shipment` states (`Packed`, `InTransit`) in one State Machine—link two separate State Machines via domain events instead.
- **State Naming:** Use adjectives/past participles or noun phrases representing stable persistence states (`Pending`, `UnderReview`, `Approved`, `Expired`), NOT transient verbs (`Validating Data`, `Sending Email`). Put transient operations after `/` on transitions (`Pending --> Approved : approve / send_email`).
- **Mandatory Non-Happy Paths:** Audit every waiting state (`Pending*`, `UnderReview`, `AwaitingPayment`) for three exits: **Reject/Fail**, **Timeout/Expire**, and **User/Admin Cancel**.

## 3. Activity Diagram Pattern (Swimlanes + 10 Core Symbols)

Core UML Activity symbols to cover cleanly in PlantUML:
1. **Initial Node** (`start`)
2. **Activity Final** (`stop`)
3. **Action** (`:Verb + Object;`)
4. **Control Flow** (sequential arrows)
5. **Decision** (`if (Condition?) then (Yes) ... else (No) ... endif`)
6. **Merge** (reconverging branches / `endif`)
7. **Fork** (`fork` — parallel concurrent execution)
8. **Join** (`end fork` — synchronization barrier)
9. **Swimlanes** (`|Actor or System Partition|`)
10. **Loop** (`repeat ... repeat while (Condition?) is (Retry)`)

```plantuml
@startuml
|Customer|
start
:Enter phone number & request OTP;
|System|
:Generate & send 6-digit OTP;
|Customer|
repeat
  :Submit OTP;
|System|
repeat while (OTP valid?) is (No [retries < 3 & TTL <= 120s])
if (OTP verified?) then (Yes)
  fork
    :Advance application to eKYC capture;
  fork again
    :Record security audit event;
  end fork
else (No - max retries or expired)
  :Lock attempt for 15 minutes & notify user;
  stop
endif
stop
@enduml
```

## 4. Deterministic Graph Validation Command

Run the standalone validator inside this skill directory on every State Diagram `.puml` file:

```bash
python3 ./scripts/validate_state_puml.py ./templates/state-template.puml
```
