---
name: ba-uml-state-activity
description: >-
  Generate UML State Diagrams and Activity Diagrams in PlantUML (Swimlanes, 10 standard Activity
  symbols, full object lifecycle states including cancel/timeout/reject paths) and audit State
  Diagrams deterministically with scripts/validate_state_puml.py to catch dead-end and unreachable
  states. Use when asked for "state diagram", "activity diagram", "plantuml", or "state machine".
---

# BA UML State & Activity Diagrammer (PlantUML + Graph Validator)

## Purpose & Context
Models object lifecycles (**State Diagrams**) and step-by-step Use Case execution flows (**Activity Diagrams**) as version-controllable **PlantUML** code—backed by a deterministic directed-graph auditor (`scripts/validate_state_puml.py`) that catches dead-end states, unreachable states, and missing terminal paths before developers write code.

Refer to [references/plantuml-state-activity.md](./references/plantuml-state-activity.md) for PlantUML templates, the 10 standard Activity symbols, and a complete eKYC State Machine example.

## Workflow

1. **For State Diagrams (Object Lifecycle Modeling):**
   - Identify the single target **Object** (e.g., `OnboardingApplication`, `Order`, `PaymentAccount`).
   - Enumerate all lifecycle states, including non-happy states: **Draft / Pending**, **Under Review**, **Approved / Active**, **Rejected**, **Expired / Timeout**, and **Cancelled / Closed**.
   - Define guarded transitions (`StateA --> StateB : trigger [guard] / action`).
   - Always include an entry transition from `[*]` and at least one terminal exit to `[*]`.

2. **Self-Healing State Graph Validation Loop:**
   - Save the PlantUML diagram to a `.puml` file and run:
     `python3 scripts/validate_state_puml.py <file.puml>`
   - Fix any reported **unreachable states** (cannot be reached from `[*]`), **dead-end states** (no path to `[*]`), or missing `@startuml`/`@enduml` delimiters, then re-run until exit code `0`.

3. **For Activity Diagrams (Use Case → Flow Mapping):**
   - Map each step of a `UC-xx` Specification directly into PlantUML Swimlanes (`|Customer|`, `|System|`, `|Ops Portal|`).
   - Use standard Activity constructs: `start`, `stop`, `if (...) then (yes) ... else (no) ... endif`, `fork / fork again / end fork`, and `repeat / repeat while`.
   - Ensure every decision branch is explicitly labeled and leads either back to a valid step or to `stop`.

## Anti-Patterns & Guardrails
- **NEVER leave a dead-end state** (a state with zero outgoing transitions to another state or `[*]`) — every non-terminal state must have a clear next step, retry, timeout, or termination transition.
- **NEVER leave an unreachable state** (a state declared or referenced with no path starting from `[*]`).
- **NEVER mix multiple Objects in one State Diagram:** One State Diagram models the lifecycle of **one** Object.
- **NEVER omit timeout, cancellation, or retry transitions** on asynchronous or approval-based workflows (e.g., OTP expiry, pending approval timeout).
- **NEVER forget `@startuml` and `@enduml`** delimiters in PlantUML output.

## Expected Deliverables
1. **State Transition Table** (`From State | Trigger / Event | Guard | To State`).
2. **Validated PlantUML Code** (`.puml`) passing `scripts/validate_state_puml.py`.
3. **Open Questions (`[TO BE CONFIRMED]`)** for missing SLA timeouts or retry caps.
