---
name: ba-usecase-spec
description: >-
  Generate UML Use Case Diagrams in PlantUML (with strict <<include>>, <<extend>>, and
  Generalization rules) and complete Use Case Specification tables separating Trigger vs.
  Pre-Condition and Alternative Flow vs. Exception Flow. Use when asked for "use case diagram",
  "use case spec", "UC specification", "include vs extend", or "main/alternative/exception flow".
---

# BA Use Case Diagram & Specification Author

## Purpose & Context
Produces clean, interview- and production-grade **Use Case Diagrams (PlantUML)** and **Use Case Specification tables (`UC-xx`)** directly traceable to `FR-xx` and `BR-xx`, ensuring developers and QA engineers have unambiguous step-by-step system behavior.

Refer to [references/usecase-rules-template.md](./references/usecase-rules-template.md) for the `<<include>>` / `<<extend>>` / Generalization matrix, full specification table template, and worked example.

## Workflow

1. **Identify Scope, Primary Actors & Secondary Actors:**
   - Place **Primary Actors** (who initiate value) on the left and **Secondary Actors** (external systems like Payment Gateway, OCR, Firebase/SMS) on the right of the System Boundary.
   - Assign every Use Case a globally unique ID (`UC-01`, `UC-02`...) linked back to `FR-xx`.

2. **Generate PlantUML Use Case Diagram:**
   - Wrap cleanly in `@startuml` / `@enduml` with `left to right direction` and an explicit `rectangle "<System Name>" { ... }` boundary.
   - Apply exact UML relationship semantics:
     - `<<include>>`: Mandatory sub-behavior always executed (`Base ..> Included : <<include>>`).
     - `<<extend>>`: Optional/conditional behavior (`Extension ..> Base : <<extend>>` — note arrow points **from Extension to Base**).
     - **Generalization (`--|>`)**: Choose 1 of N specialized variants (e.g., *Pay by QR* `--|>` *Pay Order*).

3. **Author Complete Use Case Specification Table (`UC-xx`):**
   - Include all mandatory fields from [references/usecase-rules-template.md](./references/usecase-rules-template.md): `UC ID`, `UC Name`, `Linked FR/BR`, `Actors`, `Trigger`, `Pre-Condition`, `Post-Condition`, `Main Flow`, `Alternative Flow`, and `Exception Flow`.
   - Number `Alternative Flow` and `Exception Flow` branches directly to the Main Flow step where they diverge (e.g., `4a`, `6a`).

## Anti-Patterns & Guardrails
- **NEVER confuse `Trigger` with `Pre-Condition`:** `Trigger` is the initiating action/event (e.g., *User clicks Submit* or *Daily 00:00 Cron Job*); `Pre-Condition` is the required state before starting (e.g., *Logged in, account status = Active*).
- **NEVER confuse `Alternative Flow` with `Exception Flow`:** `Alternative Flow` takes a different path and **still succeeds** (e.g., *Scan QR instead of typing account number*); `Exception Flow` is an **error/failure** that does not reach the happy-path post-condition (e.g., *Insufficient balance, OTP expired*).
- **NEVER spam `<<include>>` arrows to `Login` from every Use Case:** Move authentication into `Pre-Condition` to keep diagrams legible.
- **NEVER reverse the `<<extend>>` arrow direction:** In UML, `<<extend>>` always points from the optional extension **to** the base Use Case.
- **NEVER use `<<include>>` to model sequential time-ordered handoffs** across different actors (use an Activity Diagram or BPMN for sequential process handoffs).

## Expected Deliverables
1. **PlantUML Use Case Diagram** (`@startuml ... @enduml`).
2. **Complete Use Case Specification Table (`UC-xx`)** with traceable `FR-xx` / `BR-xx` links.
3. **Open Questions (`[TO BE CONFIRMED]`)** for any unspecified business rules or error messages.
