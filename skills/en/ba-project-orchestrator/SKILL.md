---
name: ba-project-orchestrator
description: >-
  Orchestrate an end-to-end ITBA project workflow from a raw business idea across all 6 SDLC
  Quality Gates, select the optimal skill track (Greenfield Build, Core Migration, or Post-Baseline
  CR), coordinate specialist BA skills in sequence, and maintain a living ba-spec/MASTER.md
  progress tracker verified by scripts/validate_master_tracker.py. Use when asked to "run full BA
  workflow", "orchestrate BA project", "start BA autopilot", "plan BA deliverables end-to-end",
  or "track ba-spec MASTER.md".
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: \"1.1.0\"
  category: orchestration
  sdlc_phase: end-to-end-lifecycle
---

# BA Project Orchestrator (End-to-End 6-Gate Autopilot)

## Purpose & Context
Acts as the **Lead ITBA Coordinator** when a user brings a raw project brief and wants structured, end-to-end execution across multiple BA artifacts without manually figuring out which specialist skill to invoke next. It initializes and maintains a single source-of-truth progress tracker (`ba-spec/MASTER.md`), enforces **6 Stage Quality Gates**, prevents skipping upstream discovery before technical design, and validates gate readiness with [scripts/validate_master_tracker.py](./scripts/validate_master_tracker.py).

### When NOT to Use (Negative Routing)
- **User asks for a single standalone deliverable** (e.g., *"only draw an ERD"* → `ba-erd-data-model`, *"only write a BRD"* → `ba-brd-writer`, *"only write UAT cases"* → `ba-uat-test-suite`) — invoke that specialist skill directly!

## Input Discovery Gate
Before initializing `ba-spec/MASTER.md`, capture:
1. **Project Track Type:** `Track A (Greenfield Product/Feature)`, `Track B (Legacy Core Migration & Cutover)`, or `Track C (Post-Baseline Change Request)`.
2. **Target Domain & Constraints** (Banking/FinTech, SaaS, Healthcare, E-Commerce, compliance/regulatory deadlines).
3. **Existing Artifacts** (whether raw notes, stakeholder lists, or a signed BRD already exist so completed gates can be marked `DONE`).

If project dates or stakeholder owners are unknown, scaffold `ba-spec/MASTER.md` from [templates/master-tracker-template.md](./templates/master-tracker-template.md) and flag unknowns as `[TO BE CONFIRMED]`.

## Workflow

1. **Select Track & Initialize `ba-spec/MASTER.md`:**
   - Load the canonical 6-Gate routing table from [assets/orchestration-gates-config.json](./assets/orchestration-gates-config.json) and [references/orchestration-6-gates.md](./references/orchestration-6-gates.md).
   - Generate `ba-spec/MASTER.md` using [templates/master-tracker-template.md](./templates/master-tracker-template.md) with explicit artifact filenames, owning specialist skill IDs, and Gate Exit Criteria.

2. **Execute Specialist Skills Sequentially Across 6 Quality Gates:**
   - **Gate 1 — Discovery & Scope:** `ba-stakeholder-scope` → `ba-elicitation-plan` → `ba-meeting-minutes`
   - **Gate 2 — Business Analysis & Process:** `ba-gap-ooa` → `ba-bpmn-architect` → `ba-brd-writer`
   - **Gate 3 — Functional & Behavioral Spec:** `ba-srs-writer` → `ba-usecase-spec` → `ba-uml-state-activity` → `ba-user-story`
   - **Gate 4 — Technical System Design:** `ba-screen-ui-spec` → `ba-wireframe-prototype` → `ba-rbac-audit-spec` → `ba-erd-data-model` → `ba-api-integration-spec`
   - **Gate 5 — Data, SQL & Go-Live Cutover:** `ba-sql-analytics-report` → `ba-data-migration-cutover`
   - **Gate 6 — Quality Gate, UAT & Governance:** `ba-spec-reviewer` → `ba-uat-test-suite` → `ba-change-request-impact`
   - *Why:* Passing upstream IDs (`OBJ -> BR -> FR -> SYS -> UC/US -> SCR/API -> TC`) gate by gate guarantees `100%` bi-directional RTM traceability with zero orphan requirements.
   - Study a complete worked tracker in [references/worked-example-master-tracker.md](./references/worked-example-master-tracker.md).

3. **Enforce Gate Exit Checks & Office Handover:**
   - Never advance past a Quality Gate while an upstream artifact is `BLOCKED` or fails its embedded validator.
   - After Gate 6 passes, optionally export stakeholder-ready `.docx` and `.xlsx` packages via `scripts/export_office.py`.

4. **Validate Tracker State Deterministically:**
   - Run [scripts/validate_master_tracker.py](./scripts/validate_master_tracker.py) on `ba-spec/MASTER.md`:
     ```bash
     python3 scripts/validate_master_tracker.py <path-to-MASTER.md>
     ```

- **Static Config / Schema (`assets/`):** [orchestration-gates-config.json](./assets/orchestration-gates-config.json) — 6-Gate routing matrix across Greenfield, Migration & CR tracks.

## Anti-Patterns & Guardrails
- **NEVER dump all 20 deliverables into one giant chat message**—execute gate by gate and persist each artifact to disk while updating `MASTER.md`.
- **NEVER jump directly from a raw sentence to ERD/API design** without establishing Scope, `BR-xx`, and `FR-xx` at Gates 1–2.
- **NEVER mark Overall Project Status as `READY_FOR_DEV` or `SIGN_OFF`** while any Gate 1–4 deliverable is `PENDING`/`BLOCKED` or unresolved `[TO BE CONFIRMED]` items remain.

## Expected Deliverables
1. **Living Project Tracker (`ba-spec/MASTER.md`)** structured from [templates/master-tracker-template.md](./templates/master-tracker-template.md).
2. **Deterministic Tracker Pass (`0` errors)** from [scripts/validate_master_tracker.py](./scripts/validate_master_tracker.py).
3. **Clear Next-Gate Action Prompt** naming the exact next specialist skill to invoke.

### BABOK v3 Perspectives & Extended Tracks (Gate 0 & Gate 7)
- Supports all **5 BABOK v3 Perspectives** (`Agile`, `BI`, `IT`, `Business Architecture`, `BPM`) via `python3 scripts/ba_blueprint.py "<query>" --perspective <slug>`.
- **Track D (Strategy & Business Case — Gate 0):** `ba-planning-governance` → `ba-strategy-analysis` → `ba-risk-analysis` → `ba-business-case-value`.
- **Track E (Post-Launch Solution Evaluation — Gate 7):** `ba-solution-evaluation` (Balanced Scorecard, `SLIM-xx` vs. `ELIM-xx`, Sunk Cost neutrality).
