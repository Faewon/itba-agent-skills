---
name: ba-user-story
description: >-
  Write Agile User Stories (As a <role>, I want <goal>, so that <benefit>) with 2-4 testable
  Given/When/Then Acceptance Criteria linked to FR-xx / BR-xx, and enforce INVEST criteria to
  split oversized epics into sprint-ready stories. Use when asked for "user story", "acceptance
  criteria", "AC", "Given When Then", "INVEST", or "backlog refinement".
---

# BA User Story & Acceptance Criteria Author

## Purpose & Context
Translates functional requirements (`FR-xx`) and business rules (`BR-xx`) into sprint-ready **User Stories (`US-xx`)** with unambiguous **Given/When/Then Acceptance Criteria (AC)** that developers can estimate and QA engineers can automate directly.

Refer to [references/invest-gwt-guide.md](./references/invest-gwt-guide.md) for the INVEST checklist, story-splitting heuristics, and a worked eKYC backlog example.

## Workflow

1. **Map Traceability & Role:**
   - Assign a unique ID (`US-01`, `US-02`...) and link explicitly to parent `FR-xx` and `BR-xx`.
   - Identify the exact actor/role (never write generic *"As a user"* when the role is *Retail Applicant*, *Ops Verifier*, or *Ops Approver*).

2. **Author the Story Statement:**
   - Follow: `As a <specific role>, I want <concrete capability>, so that <measurable business value>.`

3. **Write 2–4 Testable Acceptance Criteria (`Given / When / Then`):**
   - Cover at least: (a) Happy Path, (b) Validation / Business Rule boundary, and (c) Error / Edge Case (e.g., timeout, duplicate submission, permission denied).
   - Every `Then` clause must specify an observable system outcome (state change, HTTP/UI message, audit log entry).

4. **Run INVEST Quality Gate:**
   - Check **I**ndependent, **N**egotiable, **V**aluable, **E**stimable, **S**mall, **T**estable.
   - If a story spans multiple channels (App + Ops Portal) or >5 ACs, **split it into smaller vertical slices** before delivering.

## Anti-Patterns & Guardrails
- **NEVER write technical tasks disguised as User Stories** (e.g., *"As a Dev, I want to create a SQL table"* — deliver end-user or ops value instead).
- **NEVER write untestable ACs** like *"System should be fast and intuitive"* — use concrete thresholds or link `NFR-xx`.
- **NEVER invent unconfirmed business limits or fee rules:** Mark missing policy values `[TO BE CONFIRMED]` and list them under Open Questions.
- **NEVER omit error/exception scenarios** from Acceptance Criteria.

## Expected Deliverables
1. **Sprint-Ready User Stories (`US-xx`)** with `FR-xx` / `BR-xx` links and `Given/When/Then` ACs.
2. **INVEST Audit Notes** (noting any stories split for size).
3. **Open Questions (`[TO BE CONFIRMED]`)** for missing edge-case rules.
