---
name: ba-gap-ooa
description: >-
  Perform a 5-dimension ITBA GAP Analysis (As-Is vs. To-Be across Process, System, Data,
  Integration, and People/Operations/Training) and 5-step Object-Oriented Analysis (OOA: Domain
  Objects, Attributes, Methods, Relationships, Actors, Candidate Functions) with strict Actor vs.
  Object separation. Trigger on "GAP analysis", "As-Is To-Be", "OOA", "domain objects", "phân tích khoảng cách", "bảng đối tượng".
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: \"1.1.0\"
  category: business-analysis
  sdlc_phase: phase-2-analysis
---

# BA GAP Analysis & Object-Oriented Analysis (OOA)

## Purpose & Context
Bridges discovery outputs (`Stakeholder Register`, `Meeting Minutes`) into structured system analysis by isolating concrete **As-Is vs. To-Be gaps (`GAP-01..`)** across all 5 operational dimensions and decomposing the problem domain into clean **Domain Objects (`Attributes + Methods`), Relationships, and External Actors**—forming the direct precursor to ERD and Use Case specifications.

### Bundled Resources (5-Component Kit)
- **Output Template:** [templates/gap-ooa-template.md](./templates/gap-ooa-template.md)
- **5-Dimension Checklist & OOA Rules:** [references/gap-5-dimensions-ooa.md](./references/gap-5-dimensions-ooa.md)
- **Deterministic Validator:** [scripts/validate_gap_ooa.py](./scripts/validate_gap_ooa.py)

## When NOT to Use (Negative Routing)
- **Do NOT use** to map stakeholders on a Power–Interest Matrix or establish Phase 1 high-level scope chartering → use `ba-stakeholder-scope`.
- **Do NOT use** to convert raw workshop notes into decisions and action items → use `ba-meeting-minutes`.
- **Do NOT use** to write a full Business Requirements Document (`OBJ-xx`, `BR-xx`, MoSCoW `FR-xx`, quantified `NFR-xx`) → use `ba-brd-writer`.
- **Do NOT use** for detailed step-by-step Use Case flows (Basic/Alternative/Exception flows) or screen specs → use `ba-usecase-spec` or `ba-srs-writer`.
- **Do NOT use** to generate visual BPMN 2.0 swimlane `.drawio` XML diagrams → use `ba-bpmn-architect`.

## Workflow

1. **Run 5-Dimension GAP Analysis (`GAP-01..`):**
   - Using [templates/gap-ooa-template.md](./templates/gap-ooa-template.md) and [references/gap-5-dimensions-ooa.md](./references/gap-5-dimensions-ooa.md), evaluate As-Is vs. To-Be across **all 5 mandatory dimensions**:
     1. **Process**
     2. **System / Features**
     3. **Data**
     4. **Integration**
     5. **People & Operations (Training)**
   - Keep all 6 columns strictly separated: `GAP ID | Dimension | Current State (As-Is) | Target State (To-Be) | Identified Gap | Proposed Action / Solution`.
   - Tag any unconfirmed As-Is baseline fact with `[TO BE CONFIRMED]` — **never guess legacy metrics**.

2. **Execute the 5-Step OOA Pipeline:**
   - **Step 1 — Object List:** Extract nouns from the workflow, merge synonyms, infer implicit objects (e.g., *"Customer places food order"* → infer `Order`), and filter strictly by in-scope system boundaries.
   - **Step 2 — Attributes & Methods:** Enforce `Object = Attributes (persistent data stored) + Methods (actions / state transitions)`.
   - **Step 3 — Object Relationships:** Map cardinality (`1–1`, `1–N`, `N–M`) as the structural blueprint for ERD modeling.
   - **Step 4 — External Actors:** Isolate external humans and external systems interacting with or triggering the system.
   - **Step 5 — Candidate System Functions:** Map `FR-xx` / `UC-xx` candidates from `Actors + Object Methods`.

3. **Actor vs. Domain Object Quality Gate & Validation:**
   - Verify every row in the **Domain Objects** table persists state inside this system's database; entities managed purely in external systems belong only in **Actors**.
   - When writing output to a Markdown file, validate it before delivery:
     ```bash
     python3 ./scripts/validate_gap_ooa.py <path/to/gap-ooa.md>
     ```
   - Fix any missing GAP dimensions or incomplete OOA `Attributes`/`Methods` columns until exit code is `0`.

- **Static Config / Schema (`assets/`):** [gap-ooa-rules-config.json](./assets/gap-ooa-rules-config.json) — 5-dimension GAP & 5-step OOA classification config.

## Anti-Patterns & Guardrails
- **NEVER write the Solution inside the `Identified Gap` column:** First articulate *what is missing or broken* between As-Is and To-Be; put the technical or operational fix strictly in `Proposed Action / Solution`.
- **NEVER omit Data, Integration, or People/Operations/Training** from GAP Analysis—focusing solely on UI screens causes data migration and rollout failures at Go-live.
- **NEVER promote individual fields or app names into Domain Objects:** Fields like *Full Name, Phone, Address* are attributes of `Customer`, and the app name itself (*Mobile Banking App, Ops Portal*) is the system boundary, not an Object.
- **NEVER confuse `Actor` with `Domain Object`:** An entity can be both (e.g., `Customer`), or Actor-only if its record is owned exclusively by an external HRM/vendor system.
- **NEVER fabricate As-Is volumes or legacy API capabilities:** Flag unknown details as `[TO BE CONFIRMED]`.

## Expected Deliverables
1. **5-Dimension GAP Analysis Matrix (`GAP-01..`)** covering Process, System, Data, Integration, and People/Operations.
2. **Standardized 5-Step OOA Package** (`Actors Table` + `Domain Objects Table` with `Attributes` & `Methods` + `Candidate Functions`), verified by [scripts/validate_gap_ooa.py](./scripts/validate_gap_ooa.py).
3. **Open Questions (`[TO BE CONFIRMED]`)** ready for handoff to `ba-brd-writer`, `ba-bpmn-architect`, or `ba-usecase-spec`.
