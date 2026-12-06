---
name: ba-usecase-spec
description: >-
  Trigger when asked for "use case diagram", "use case spec", "UC specification", "include vs
  extend", "main/alternative/exception flow", "đặc tả use case", or "vẽ use case". Generate UML
  Use Case Diagrams in PlantUML (with strict <<include>>, <<extend>>, and Generalization
  semantics) and 13-field Use Case Specifications (UC-xx) cleanly separating Trigger vs.
  Pre-Condition and Alternative Flow (4a) vs. Exception Flow (E1), backed by deterministic spec
  validation.
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: "1.1.0"
  category: functional-spec
  sdlc_phase: phase-3-functional-spec
---

# BA Use Case Diagram & 13-Field Specification Author

## Purpose & Context
Produces production- and interview-grade **UML Use Case Diagrams (PlantUML)** and **13-field Use Case Specifications (`UC-xx`)** directly traceable to `FR-xx`, `BR-xx`, and `NFR-xx`—backed by [scripts/validate_usecase_spec.py](./scripts/validate_usecase_spec.py) so developers and QA engineers receive unambiguous actor-system step flows with zero UML anti-patterns.

## Bundled Resources (5-Component Standard)
- **Rules & Semantics Reference:** [references/usecase-rules-template.md](./references/usecase-rules-template.md) — Core distinction matrix (`Trigger` vs `Pre-Condition`, `Alternative` vs `Exception`, `<<include>>` vs `<<extend>>` vs `Generalization`) and 13-field guide.
- **13-Field Spec Template:** [templates/usecase-spec-template.md](./templates/usecase-spec-template.md) — Ready-to-customize `UC-xx` Markdown template separating `Trigger` vs `Pre-Condition` and `4a` Alternative Flows vs `E1` Exception Flows.
- **PlantUML Diagram Template:** [templates/usecase-diagram-template.puml](./templates/usecase-diagram-template.puml) — System Boundary `rectangle`, Primary/Secondary actors, `<<include>>`, `<<extend>>`, and Generalization (`--|>`).
- **Spec & Diagram Validator CLI:** [scripts/validate_usecase_spec.py](./scripts/validate_usecase_spec.py) — Verifies `UC-\d+` IDs, mandatory fields, and flags the `<<include>> Login` anti-pattern.

## When NOT to Use (Negative Routing)
- **Agile Sprint backlog User Stories (`US-xx`) with `As a / I want / So that`, INVEST splitting, and `Given/When/Then` Acceptance Criteria** → use `ba-user-story`.
- **Single-object lifecycle State Machines (`Pending -> Approved -> Expired`) or visual Swimlane Activity Diagrams** → use `ba-uml-state-activity`.
- **Cross-department As-Is / To-Be BPMN 2.0 process choreography with Pools and Message Flows** → use `ba-bpmn-architect`.
- **REST/Webhook API request-response JSON schemas, HTTP status codes, and microservice Sequence Diagrams** → use `ba-api-integration-spec`.
- **Pre-development quality audit and cross-artifact traceability verification across BRD/SRS/UC/UAT** → use `ba-spec-reviewer`.

## Workflow

1. **Scope System Boundary, Primary Actors & Secondary Actors:**
   - Place **Primary Actors** (who initiate the goal to obtain value) on the left and **Secondary Actors** (external systems such as Payment Switch, OCR/eKYC API, SMS/SmartOTP) on the right of the System Boundary (`<<Secondary>>`).
   - Assign every Use Case a globally unique `UC-xx` ID (`UC-01`, `UC-02`...) mapped explicitly to `FR-xx` and `BR-xx`.

2. **Generate PlantUML Use Case Diagram:**
   - Start from [templates/usecase-diagram-template.puml](./templates/usecase-diagram-template.puml): wrap in `@startuml` / `@enduml` with `left to right direction` and `rectangle "<System Name>" { ... }`.
   - Enforce strict UML relationship semantics from [references/usecase-rules-template.md](./references/usecase-rules-template.md):
     - `<<include>>`: Mandatory sub-behavior always executed (`Base ..> Included : <<include>>`).
     - `<<extend>>`: Optional/conditional behavior (`Extension ..> Base : <<extend>>` — arrow points **from Extension to Base**).
     - **Generalization (`--|>`)**: Specialized 1-of-N variant (`Child --|> Parent`, e.g., *Transfer by QR* `--|>` *Execute Transfer*).

3. **Author the 13-Field Use Case Specification (`UC-xx`):**
   - Populate all 13 fields in [templates/usecase-spec-template.md](./templates/usecase-spec-template.md): `UC ID`, `UC Name`, `Priority & Frequency`, `Linked Requirements`, `Brief Description`, `Primary Actor`, `Secondary Actor(s)`, `Trigger`, `Pre-Condition`, `Post-Condition` (Success + Minimal Failure Guarantee), `Main Flow`, `Alternative Flows` (`1a`, `4a`...), and `Exception Flows` (`E1`, `E2`...).
   - Key every `Alternative Flow` (`4a`) and `Exception Flow` (`E1`) directly to the exact `Main Flow` step where it diverges, and state where it rejoins or terminates.

4. **Run Deterministic Validation Loop:**
   - Validate generated `.md` and `.puml` files before handoff:
     ```bash
     python3 ./scripts/validate_usecase_spec.py <usecase-spec.md> [usecase-diagram.puml]
     ```
   - Fix any missing mandatory fields or `<<include>> Login` violations until exit code `0`.

- **Static Config / Schema (`assets/`):** [usecase-13-fields-schema.json](./assets/usecase-13-fields-schema.json) — 13-field Use Case schema & UML 2.5 arrow rules config.

## Anti-Patterns & Guardrails
- **NEVER confuse `Trigger` with `Pre-Condition`:** `Trigger` is the initiating action/event (e.g., *User taps Submit* or *00:00 Cron Job*); `Pre-Condition` is the prior state that must already hold (e.g., *Authenticated session, account status = `Active`*).
- **NEVER confuse `Alternative Flow` with `Exception Flow`:** `Alternative Flow` (`4a`) follows a different valid path and **still succeeds**; `Exception Flow` (`E1`) handles an **error/failure** that does not satisfy the success post-condition.
- **NEVER draw `<<include>>` arrows to `Login` / `Authenticate` from business Use Cases:** Put authentication in `Pre-Condition` so diagrams stay clean and UML-compliant.
- **NEVER reverse the `<<extend>>` arrow direction:** `<<extend>>` always points from the optional extension Use Case **to** the base Use Case.
- **NEVER use `<<include>>` to chain sequential multi-actor workflow steps** over time (use an Activity Diagram or BPMN for chronological handoffs).
- **NEVER fabricate unconfirmed business limits, timeouts, or exact error copy:** Tag missing policy rules with `[TO BE CONFIRMED]`.

## Expected Deliverables
1. **PlantUML Use Case Diagram** (`.puml` or fenced `plantuml` block) with clean System Boundary and UML relationships.
2. **13-Field Use Case Specification (`UC-xx`)** linked to `FR-xx` / `BR-xx` and passing [scripts/validate_usecase_spec.py](./scripts/validate_usecase_spec.py).
3. **Open Questions (`[TO BE CONFIRMED]`)** capturing any unconfirmed business rules, limits, or error handling policies.
