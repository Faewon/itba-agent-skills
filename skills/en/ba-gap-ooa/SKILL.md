---
name: ba-gap-ooa
description: >-
  Perform a 5-dimension GAP Analysis (As-Is vs. To-Be across Process, System, Data, Integration,
  and Operations/Training) and 5-step Object-Oriented Analysis (OOA: Objects, Attributes/Methods,
  Relationships, Actors, System Functions) with strict Actor vs. Object separation. Use when asked
  for "GAP analysis", "As-Is To-Be", "OOA", "object analysis", or "domain object table".
---

# BA GAP Analysis & Object-Oriented Analysis (OOA)

## Purpose & Context
Bridges discovery outputs (`Stakeholder Register`, `Meeting Minutes`) into structured system analysis by isolating concrete **As-Is vs. To-Be gaps (`GAP-xx`)** and decomposing the problem domain into clean **Objects, Attributes, Methods, Relationships, and Actors**—creating the direct foundation for ERD and Use Case modeling.

Refer to [references/gap-5-dimensions-ooa.md](./references/gap-5-dimensions-ooa.md) for the 5-dimension checklist, OOA filtering rules, and a worked eKYC example.

## Workflow

1. **Run 5-Dimension GAP Analysis (`GAP-01..`):**
   - Evaluate As-Is vs. To-Be across all 5 dimensions: **Process**, **System / Features**, **Data**, **Integration**, and **People / Operations / Training**.
   - Keep columns strictly separated: `GAP ID | Dimension | Current State (As-Is) | Target State (To-Be) | Identified Gap | Proposed Action / Solution`.
   - Flag missing current-state facts as `[TO BE CONFIRMED]`.

2. **Execute 5-Step OOA Pipeline:**
   - **Step 1 — Object List:** Extract nouns from the workflow, merge synonyms, infer implicit objects (e.g., *"Customer places food order"* → infer `Order`), and filter by system scope.
   - **Step 2 — Attributes & Methods:** Define `Object = Attributes (data stored) + Methods (actions/state changes)`.
   - **Step 3 — Object Relationships:** Map cardinality (`1-1`, `1-N`, `N-M`) as the direct precursor to ERD.
   - **Step 4 — Actors:** Identify external humans/systems interacting with or triggering the system.
   - **Step 5 — System Functions:** Map candidate functions (`FR-xx` / `UC-xx`) from Methods + Actors.

3. **Run Actor vs. Object Quality Gate:**
   - Verify every item in the Object table stores persistent data inside the system.
   - Entities that only interact externally without being managed in this system's database belong strictly to **Actors**, not Objects.

## Anti-Patterns & Guardrails
- **NEVER write the Solution inside the `Identified Gap` column:** First state *what is missing or broken* between As-Is and To-Be; put the technical/process fix in the `Proposed Action` column.
- **NEVER omit Data, Integration, or Training/Operations** from GAP Analysis (focusing only on UI features causes Go-live failures).
- **NEVER promote attributes or app names into Objects:** Fields like *Full Name, Phone, Address* are attributes of `Customer`, and the app name itself (e.g., *Mobile Banking App*) is the system boundary, not an Object.
- **NEVER confuse `Actor` with `Object`:** An entity can be both (e.g., `Customer`), or Actor-only if managed in an external system (e.g., a teller managed in external HRM).

## Expected Deliverables
1. **5-Dimension GAP Analysis Table (`GAP-xx`)**.
2. **Standardized OOA Table** (`Object | Attributes | Methods | Relationships | Related Actors`).
3. **Open Questions (`[TO BE CONFIRMED]`)** ready for handoff to `ba-brd-writer` or `ba-usecase-spec`.
