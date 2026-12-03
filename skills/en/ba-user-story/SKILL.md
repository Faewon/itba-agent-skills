---
name: ba-user-story
description: >-
  Write sprint-ready Agile User Stories (US-xx: As a <role>, I want <goal>, so that <benefit>) with
  testable BDD Given/When/Then Acceptance Criteria traced to FR-xx / BR-xx, enforce INVEST vertical
  story splitting, and deterministically validate story structure. Trigger when asked for "user
  story", "acceptance criteria", "AC", "Given When Then", "BDD", "INVEST", "backlog refinement",
  "viết user story", or "tiêu chí chấp nhận".
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: \"1.1.0\"
  category: agile-backlog
  sdlc_phase: phase-3-functional-spec
---

# BA User Story & BDD Acceptance Criteria Author

## Purpose & Context
Translates functional requirements (`FR-xx`) and business rules (`BR-xx`) into sprint-ready **Agile User Stories (`US-xx`)** with unambiguous **BDD `Given/When/Then` Acceptance Criteria (AC)** that developers can estimate and QA engineers can automate directly—backed by [scripts/validate_user_stories.py](./scripts/validate_user_stories.py).

## Bundled Resources (5-Component Standard)
- **INVEST & BDD Reference:** [references/invest-gwt-guide.md](./references/invest-gwt-guide.md) — INVEST quality gate table, 5 vertical story-splitting heuristics, and worked eKYC examples.
- **Agile Backlog Template:** [templates/user-story-backlog-template.md](./templates/user-story-backlog-template.md) — Multi-story `US-xx` backlog template demonstrating App vs. Ops vertical slicing, INVEST checklists, and `Given/When/Then` ACs.
- **Backlog Validator CLI:** [scripts/validate_user_stories.py](./scripts/validate_user_stories.py) — Verifies `US-\d+` IDs, canonical story format, and `>= 2` complete `Given/When/Then` blocks per story.

## When NOT to Use (Negative Routing)
- **13-field Use Case Specifications (`UC-xx`: `Trigger`, `Pre-Condition`, `Main/Alternative/Exception Flow`) or PlantUML Use Case Diagrams** → use `ba-usecase-spec`.
- **High-level Business Requirements (`BR-xx`), Functional Requirements (`FR-xx`), and quantified Non-Functional Requirements (`NFR-xx`)** → use `ba-brd-writer` / `ba-srs-writer`.
- **Comprehensive UAT test scripts (`TC-xx`), test data sets, and UAT execution sign-off packs** → use `ba-uat-test-suite`.
- **Object lifecycle State Machines (`Pending -> Approved -> Expired`) or Swimlane Activity Diagrams** → use `ba-uml-state-activity`.
- **Pre-development quality review and cross-artifact traceability audit** → use `ba-spec-reviewer`.

## Workflow

1. **Map Traceability & Specific Persona Role:**
   - Assign a unique ID (`US-01`, `US-02`...) and link explicitly to parent `FR-xx`, `BR-xx`, and relevant `NFR-xx`.
   - Name the exact persona/role—never write generic *"As a user"* when the actor is *Retail Applicant*, *Operations Verifier*, or *Compliance Approver*.

2. **Author the Canonical Story Statement:**
   - Follow [templates/user-story-backlog-template.md](./templates/user-story-backlog-template.md):
     `As a <specific role>, I want <concrete capability>, so that <measurable business value>.`

3. **Write 2–5 Testable BDD Acceptance Criteria (`Given / When / Then`):**
   - Cover at minimum: (a) **Happy Path**, (b) **Validation / Business Rule Boundary**, and (c) **Exception / Security / Concurrency Edge Case** (timeout, retry lockout, duplicate submission, `403/409` conflict).
   - Every `Then` clause must assert an observable system outcome (persisted status transition, exact UI/API message, audit log entry).

4. **Enforce INVEST Gate & Deterministic Validation:**
   - Audit **I**ndependent, **N**egotiable, **V**aluable, **E**stimable, **S**mall, **T**estable using [references/invest-gwt-guide.md](./references/invest-gwt-guide.md). If a story spans Customer App + Ops Portal or exceeds 5 ACs, **split it into vertical slices** (never horizontal Frontend-only / Backend-only tasks).
   - Validate the generated Markdown backlog file:
     ```bash
     python3 ./scripts/validate_user_stories.py <backlog.md>
     ```
   - Fix any missing `US-xx` IDs, malformed story statements, or incomplete `Given/When/Then` blocks until exit code `0`.

- **Static Config / Schema (`assets/`):** [invest-splitting-config.json](./assets/invest-splitting-config.json) — INVEST gate & vertical story-splitting patterns config.

## Anti-Patterns & Guardrails
- **NEVER write technical tasks disguised as User Stories** (e.g., *"As a Developer, I want to create a PostgreSQL table"* or horizontal *"Build UI only"* slices—slice vertically by end-to-end user/ops value).
- **NEVER write generic `"As a user"`** when distinct roles have different permissions and workflows.
- **NEVER write untestable ACs** (*"System should be fast, clean, and intuitive"*) — enforce observable outcomes or link quantified `NFR-xx`.
- **NEVER invent unconfirmed business limits, lockout durations, or fee policies:** Mark missing thresholds `[TO BE CONFIRMED]` and list them under Open Questions.
- **NEVER omit negative/exception scenarios** from Acceptance Criteria.

## Expected Deliverables
1. **Sprint-Ready User Story Backlog (`US-xx`)** with `FR-xx` / `BR-xx` links and `>= 2` `Given/When/Then` ACs per story, passing [scripts/validate_user_stories.py](./scripts/validate_user_stories.py).
2. **INVEST & Story-Splitting Notes** documenting how epics or multi-channel features were sliced.
3. **Open Questions (`[TO BE CONFIRMED]`)** for any unconfirmed business rule boundaries.
