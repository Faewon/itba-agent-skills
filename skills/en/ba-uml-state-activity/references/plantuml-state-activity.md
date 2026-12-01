# Reference: PlantUML State & Activity Diagrams

## 1. Validated State Diagram Pattern (Account Onboarding)

```plantuml
@startuml
[*] --> Draft : start_application
Draft --> PendingOTP : submit_phone
PendingOTP --> Draft : otp_expired [retries < 3]
PendingOTP --> Expired : otp_timeout
PendingOTP --> PendingEKYC : verify_otp_ok
PendingEKYC --> AutoApproved : liveness_and_ocr_pass
PendingEKYC --> PendingOpsReview : manual_review_flagged
PendingOpsReview --> Approved : ops_approve
PendingOpsReview --> Rejected : ops_reject [reason_selected]
AutoApproved --> Active : activate_account
Approved --> Active : activate_account
Active --> [*]
Rejected --> [*]
Expired --> [*]
@enduml
```

## 2. Activity Diagram Pattern (Swimlanes + 10 Core Symbols)
Core Activity symbols to cover cleanly in PlantUML:
1. Initial Node (`start`) · 2. Activity Final (`stop`) · 3. Action (`:Action;`) · 4. Control Flow (arrows) · 5. Decision (`if / else / endif`) · 6. Merge · 7. Fork (`fork`) · 8. Join (`end fork`) · 9. Swimlanes (`|Actor|`) · 10. Loop (`repeat / repeat while`).

```plantuml
@startuml
|Customer|
start
:Enter phone number & request OTP;
|System|
:Generate & send OTP;
|Customer|
repeat
  :Submit OTP;
|System|
repeat while (OTP valid?) is (No [retries < 3])
if (OTP verified?) then (Yes)
  :Proceed to eKYC capture;
else (No - max retries)
  :Lock attempt & notify user;
  stop
endif
stop
@enduml
```

## 3. Graph Validation Command
```bash
python3 scripts/validate_state_puml.py path/to/lifecycle.puml
```
