---
name: ba-decision-rules-model
description: >-
  Model repeatable operational business decisions and domain semantics using BABOK v3 Business
  Rules Analysis (10.9: Definitional vs. Behavioural Rules), DMN Decision Modelling (10.17: Decision
  Tables with Hit Policies Unique/First/Priority/Collect and Decision Requirements), Concept
  Modelling (10.11: Noun & Verb Concepts), and Data Flow Diagrams (10.13: Context & Level-0 DFD),
  verified by scripts/validate_decision_rules.py. Trigger when asked for "DMN decision table",
  "decision modelling", "business rules analysis", "definitional vs behavioural rules", "hit policy",
  "concept model", or "data flow diagram DFD".
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: \"1.1.0\"
  category: business-analysis
  sdlc_phase: phase-3-functional-spec
---

# BABOK v3 Decision Modelling (DMN), Business Rules, Concept Model & DFD Specialist

## Purpose & Context
Operationalizes four core **BABOK® Guide v3 Chapter 10** modeling techniques that eliminate prose ambiguity in complex approval, pricing, scoring, and data-movement rules:
- **Business Rules Analysis (`10.9`):** Explicitly separates **Definitional Rules** (terms/calculations) from **Behavioural Rules** (operative constraints).
- **Decision Modelling (`10.17`):** Models repeatable multi-condition logic as **DMN Decision Tables (`DMN-xx`)** with explicit **Hit Policies** (`Unique`, `First`, `Priority`, `Collect`).
- **Concept Modelling (`10.11`):** Captures domain Noun & Verb concepts cleanly.
- **Data Flow Diagrams (`10.13`):** Maps External Entities, Processes, Data Stores, and Data Flows (Context & Level-0).

### Bundled Resources (5-Component Kit)
- **Decision Rules & DFD Template:** [templates/decision-rules-model-template.md](./templates/decision-rules-model-template.md)
- **DMN, Rules, Concept & DFD Guide:** [references/babok-dmn-rules-dfd-guide.md](./references/babok-dmn-rules-dfd-guide.md)
- **Worked Example (Credit / eKYC DMN):** [references/worked-example-credit-dmn.md](./references/worked-example-credit-dmn.md)
- **DMN Hit Policies Config:** [assets/dmn-hit-policies.json](./assets/dmn-hit-policies.json)
- **Deterministic Validator:** [scripts/validate_decision_rules.py](./scripts/validate_decision_rules.py)

### When NOT to Use (Negative Routing)
- **Do NOT use** for end-to-end BPMN 2.0 swimlane `.drawio` workflows → use `ba-bpmn-architect`.
- **Do NOT use** for physical 3NF database schemas → use `ba-erd-data-model`.

## Workflow

1. **Classify Business Rules (`BR-xx`) as Definitional vs. Behavioural (BABOK 10.9):**
   - Separate structural definitions/formulas (`Definitional`) from enforceable constraints (`Behavioural`) so rules remain reusable across channels.

2. **Build DMN Decision Table (`DMN-xx`) with Explicit Hit Policy (BABOK 10.17):**
   - Declare a valid DMN Hit Policy (`Unique`, `First`, `Priority`, `Any`, `Collect`, or `Rule Order`), clearly separate Input Condition columns from Output Decision columns, and verify complete boundary coverage with zero unintentional overlaps.

3. **Add Concept Model (`10.11`) and/or Data Flow Diagram (`10.13`):**
   - Document domain Noun/Verb concepts or a Context/Level-0 DFD listing **External Entities**, **Processes**, **Data Stores**, and **Data Flows**. Refer to [references/babok-dmn-rules-dfd-guide.md](./references/babok-dmn-rules-dfd-guide.md) and [references/worked-example-credit-dmn.md](./references/worked-example-credit-dmn.md).

4. **Deterministic Validation Loop:**
   ```bash
   python3 ./scripts/validate_decision_rules.py <path/to/decision-rules.md>
   ```

## Anti-Patterns & Guardrails
- **NEVER bury multi-condition routing/pricing logic in prose paragraphs:** Use a structured DMN Decision Table.
- **NEVER omit the DMN Hit Policy:** Without a Hit Policy (`Unique` vs. `First`), overlapping rows produce non-deterministic runtime outcomes.
- **NEVER mix Definitional formulas with Behavioural enforcement rules.**
- **NEVER draw DFD flows directly between two External Entities or two Data Stores without a Process in between.**

## Expected Deliverables
1. Complete Business Rules, DMN Decision Table & Concept/DFD spec validated by [scripts/validate_decision_rules.py](./scripts/validate_decision_rules.py).
2. **Next Step Handoff:** Feed DMN tables directly into `ba-srs-writer` and `ba-uat-test-suite` (boundary value cases).
