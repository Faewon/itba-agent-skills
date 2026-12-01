---
name: ba-spec-reviewer
description: >-
  Audit BRD, SRS, Use Case specs, and UML/BPMN artifacts against a severity-ranked ITBA review
  checklist (Critical / Major / Minor), run deterministic cross-artifact traceability checks via
  scripts/audit_spec_traceability.py (BR <-> FR <-> UC/US & unresolved [TO BE CONFIRMED] markers),
  and issue a Pass / Fail verdict. Use when asked to "review SRS", "review BRD", "audit spec",
  "check traceability", or "find requirement gaps".
---

# BA Specification Reviewer & Traceability Auditor

## Purpose & Context
Acts as a senior ITBA Quality Gate before engineering handover—combining a **12-rule severity checklist** (`data/review-checklist.csv`) with a **deterministic Python traceability auditor (`scripts/audit_spec_traceability.py`)** to catch orphan requirements, unresolved `[TO BE CONFIRMED]` gaps, vague NFRs, security red flags, and broken UML/BPMN models.

Refer to [references/review-rubric.md](./references/review-rubric.md) for severity definitions, pass/fail thresholds, and the standard Defect Report table.

## Workflow

1. **Run Deterministic Auditors First (When Files Exist):**
   - Run traceability audit across BRD/SRS & Use Case/User Story files:
     `python3 scripts/audit_spec_traceability.py <spec_dir_or_files...>`
   - If `.puml` State Diagrams exist, run `python3 scripts/validate_state_puml.py <file.puml>`.
   - If `.drawio` BPMN files exist, run `python3 scripts/validate_drawio_xml.py <file.drawio>`.

2. **Audit Against the 12-Rule Checklist (`data/review-checklist.csv`):**
   - Check **Traceability (`REV-01`)**: Every `Must-Have` `FR-xx` maps to at least one `UC-xx` or `US-xx`.
   - Check **Security & Data Integrity (`REV-02`)**: PII encryption, Idempotency Key on financial APIs, Maker–Checker, no unsafe chat-upload KYC.
   - Check **Open Confirmations (`REV-03`)**: Flag every remaining `[TO BE CONFIRMED]` / `[CẦN XÁC NHẬN]`.
   - Check **Quantified NFRs (`REV-04`)**, **App vs. Ops Scope (`REV-05`)**, **Stakeholder/OOA/UML/BPMN semantics (`REV-06..12`)**.

3. **Compile Severity-Ranked Defect Report & Verdict:**
   - Log every finding with `Defect ID | Severity | Location | Issue Description | Recommended Fix`.
   - Apply the strict **Pass / Fail Rule** from [references/review-rubric.md](./references/review-rubric.md):
     - **PASS:** `0 Critical` defects and `<= 2 Major` defects (with documented owner/ETA).
     - **FAIL (Rework Required):** Any `Critical` defect (`>= 1`) or `>= 3 Major` defects.

## Anti-Patterns & Guardrails
- **NEVER issue a vague "looks good overall" review:** Every pass or fail must cite concrete artifact locations and rule IDs (`REV-xx`).
- **NEVER approve a sign-off spec containing unresolved `[TO BE CONFIRMED]` markers** or unquantified NFRs.
- **NEVER skip deterministic script checks** when `.md`, `.puml`, or `.drawio` files are available in the workspace.

## Expected Deliverables
1. **Executive Verdict (`PASS` / `FAIL`)** with defect counts (`Critical / Major / Minor`).
2. **Traceability Coverage Summary** (from `scripts/audit_spec_traceability.py`).
3. **Prioritized Defect Report Table** with concrete fixes.
