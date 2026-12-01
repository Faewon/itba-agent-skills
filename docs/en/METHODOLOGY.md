# ITBA Methodology, ID Conventions & Quality Gates

Internal specification governing all 9 skills in `itba-agent-skills` so every artifact produced across discovery, analysis, modeling, and review supports **bi-directional traceability** and deterministic auditing.

---

## 1. Standard ID Conventions

| Prefix | Meaning | Example | Produced By |
| :---: | :--- | :--- | :--- |
| `OBJ-xx` | Business Objective | `OBJ-01` | `ba-brd-writer` |
| `DEC-xx` | Confirmed Meeting Decision | `DEC-01` | `ba-meeting-minutes` |
| `OQ-xx` | Open Question / Pending Confirmation | `OQ-01` | All skills |
| `BR-xx` | Business Rule | `BR-01` | `ba-brd-writer` |
| `FR-xx` | Functional Requirement | `FR-01` | `ba-brd-writer` |
| `NFR-xx` | Non-Functional Requirement | `NFR-01` | `ba-brd-writer` |
| `GAP-xx` | Current-to-Future State Gap | `GAP-01` | `ba-gap-ooa` |
| `UC-xx` | Use Case | `UC-01` | `ba-usecase-spec` |
| `US-xx` | User Story | `US-01` | `ba-user-story` |

---

## 2. Stage Quality Gates

1. **Gate 1 (Discovery → Analysis):**
   - Stakeholders are classified on the Power–Interest Matrix and project boundaries (**In-Scope / Out-of-Scope**) are explicitly separated.
   - Unresolved meeting items are isolated as `OQ-xx`, never mixed into confirmed decisions (`DEC-xx`).
2. **Gate 2 (Analysis → Modeling):**
   - Every `FR-xx` is assigned to a specific channel (`Customer App` vs. `Ops Portal`) and a **MoSCoW** priority.
   - Every `NFR-xx` is quantified with measurable, testable targets (`CCU`, `< Xs`, `SLA %`, `Idempotency Key`, encryption standards).
   - OOA tables strictly distinguish external `Actors` from system `Objects`.
3. **Gate 3 (Modeling → Review & Handover):**
   - State Diagrams contain zero dead-end states and zero unreachable states.
   - Use Case Specifications clearly separate `Pre-conditions` vs. `Triggers`, and `Alternate Flows` vs. `Exception Flows`.
   - 100% of `Must Have` functional requirements (`FR-xx`) map to at least one `UC-xx` or `US-xx`.

---

## 3. Anti-Hallucination Rule
- Whenever factual inputs are missing (names, deadlines, limits, SLAs, fee policies), **explicitly mark `[TO BE CONFIRMED]`** rather than inventing numbers or policies.
- Any temporary assumption required to proceed must be listed explicitly in the **Assumptions** section for stakeholder sign-off.
