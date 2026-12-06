---
name: ba-uml-state-activity
description: >-
  Trigger when users ask for a "state diagram", "state machine", "object lifecycle", "activity
  diagram", "swimlane flow", "plantuml state", "biểu đồ trạng thái", or "biểu đồ hoạt động".
  Generate UML State Diagrams and Swimlane Activity Diagrams in PlantUML covering full
  single-object lifecycles (Pending, UnderReview, Approved, Rejected, Expired, Cancelled) and
  the 10 standard Activity constructs, backed by deterministic graph validation to prevent
  dead-end and unreachable states.
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: "1.1.0"
  category: behavioral-modeling
  sdlc_phase: phase-3-functional-spec
---

# BA UML State & Activity Diagrammer (PlantUML + Graph Validator)

## Purpose & Context
Models single-object lifecycles (**UML State Machine Diagrams**) and step-by-step Use Case execution flows (**UML Swimlane Activity Diagrams**) as version-controllable **PlantUML** code—backed by a deterministic directed-graph auditor ([scripts/validate_state_puml.py](./scripts/validate_state_puml.py)) that catches dead-end states, trapped cycles, unreachable states, and missing terminal paths before developers write code.

## Bundled Resources (5-Component Standard)
- **Reference Guide:** [references/plantuml-state-activity.md](./references/plantuml-state-activity.md) — State Transition Table standard, eKYC State Machine pattern, and the 10 core Activity constructs.
- **State Machine Template:** [templates/state-template.puml](./templates/state-template.puml) — Validated PlantUML State Machine (`[*]`, `Pending`, `UnderReview`, `Approved`, `Rejected`, `Expired`, `Cancelled` → `[*]`).
- **Activity Diagram Template:** [templates/activity-template.puml](./templates/activity-template.puml) — Multi-actor Swimlane Activity template with loops, decisions, and parallel `fork` / `end fork`.
- **Graph Validator CLI:** [scripts/validate_state_puml.py](./scripts/validate_state_puml.py) — Standalone forward/reverse BFS auditor verifying reachability from `[*]` and termination to `[*]`.

## When NOT to Use (Negative Routing)
- **API request/response payloads, HTTP error codes, or microservice Sequence Diagrams** → use `ba-api-integration-spec`.
- **Database entities, primary/foreign keys, and cardinalities (ERD / Data Dictionary)** → use `ba-erd-data-model`.
- **Cross-company or cross-department As-Is / To-Be business processes requiring BPMN 2.0 Pools, Message Flows, and Timer Boundary Events** → use `ba-bpmn-architect`.
- **13-field `UC-xx` Use Case Specifications (`Trigger`, `Pre-Condition`, `Main/Alternative/Exception Flow`)** → use `ba-usecase-spec`.
- **Sprint backlog User Stories (`US-xx`) with `Given/When/Then` Acceptance Criteria** → use `ba-user-story`.

## Workflow

1. **For State Diagrams (Single-Object Lifecycle Modeling):**
   - Identify the **single target Object** (e.g., `OnboardingApplication`, `Order`, `PaymentAccount`) and trace it to `FR-xx` / `BR-xx`.
   - Start from [templates/state-template.puml](./templates/state-template.puml) and enumerate all persistence states, explicitly covering non-happy paths: **Draft / Pending**, **UnderReview**, **Approved / Active**, **Rejected**, **Expired / Timeout**, and **Cancelled / Closed**.
   - Define guarded transitions using `StateA --> StateB : event_trigger [guard_condition] / side_effect_action`.
   - Always include an initial transition from `[*]` and terminal transitions to `[*]`, paired with a Markdown **State Transition Table**.

2. **Self-Healing State Graph Validation Loop:**
   - Save every State Diagram to a `.puml` file and execute the bundled validator:
     ```bash
     python3 ./scripts/validate_state_puml.py <path/to/state-diagram.puml>
     ```
   - Fix any reported **unreachable states** (no path from `[*]`), **dead-end / trapped-cycle states** (no path to `[*]`), or missing `@startuml` / `@enduml` tags, then re-run until exit code `0`.

3. **For Activity Diagrams (Use Case → Swimlane Control Flow):**
   - Map each step of a `UC-xx` Specification into PlantUML Swimlanes (`|Customer|`, `|System|`, `|Operations Reviewer|`) based on [templates/activity-template.puml](./templates/activity-template.puml).
   - Apply the 10 standard Activity constructs documented in [references/plantuml-state-activity.md](./references/plantuml-state-activity.md): `start`, `stop`, `:Action;`, sequential arrows, `if (...) then (Yes) ... else (No) ... endif`, merge points, `fork / fork again / end fork`, Swimlanes, and bounded `repeat / repeat while` loops.
   - Ensure every decision guard is mutually exclusive and every branch reaches a valid merge or `stop`.

- **Static Config / Schema (`assets/`):** [plantuml-theme.cfg](./assets/plantuml-theme.cfg) — Editorial PlantUML skinparam theme config.

## Anti-Patterns & Guardrails
- **NEVER leave a dead-end or trapped-cycle state** (a state with zero directed paths reaching `[*]`) — every non-terminal state must have a valid progression, retry, timeout, cancellation, or termination path.
- **NEVER leave an unreachable state** (a state declared or referenced with no path starting from `[*]`).
- **NEVER mix multiple Objects in one State Diagram:** One State Diagram models the lifecycle of **one** entity (`Order` vs `Shipment` require two separate State Machines).
- **NEVER name states as transient action verbs** (e.g., `Sending Email` or `Validating Form`); states represent persistent conditions (`Pending`, `UnderReview`), while actions belong on transitions.
- **NEVER omit timeout, cancellation, or retry caps** on asynchronous or approval workflows—if SLA durations or retry limits are unspecified, mark them `[TO BE CONFIRMED]` instead of guessing numbers.
- **NEVER forget `@startuml` and `@enduml`** delimiters in PlantUML output.

## Expected Deliverables
1. **State Transition Table** (`From State | Event / Trigger | Guard | Action | To State`).
2. **Validated PlantUML Code** (`.puml`) passing [scripts/validate_state_puml.py](./scripts/validate_state_puml.py) with exit code `0` (for State Diagrams) and/or balanced Swimlane Activity PlantUML.
3. **Open Questions (`[TO BE CONFIRMED]`)** listing any unconfirmed SLA timeouts, expiry windows, or retry limits.
