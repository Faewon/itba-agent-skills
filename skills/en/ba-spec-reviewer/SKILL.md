---
name: ba-spec-reviewer
description: >-
  Audit BRD, SRS, Use Case specs, Agile User Stories, ERD, API/Sequence contracts, Screen/RBAC
  specs, UML/BPMN diagrams, and UAT coverage against a 16-rule severity rubric (REV-01..REV-16),
  execute deterministic cross-artifact traceability checks, and issue a formal PASS/FAIL verdict.
  Trigger when asked to "review SRS", "review BRD", "audit specification", "check traceability",
  "find requirement gaps", "rà soát đặc tả", or "soát lỗi SRS".
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: \"1.1.0\"
  category: quality-governance
  sdlc_phase: phase-6-qa-governance
---

# BA Specification Reviewer & Cross-Artifact Traceability Auditor

## Purpose & Context
Acts as a senior ITBA Quality Gate prior to engineering implementation or UAT sign-off—combining a self-contained **16-rule severity checklist (`REV-01`..`REV-16`)** with a deterministic Python traceability auditor ([scripts/audit_spec_traceability.py](./scripts/audit_spec_traceability.py)) to catch orphan `FR-xx` requirements, broken `BR-xx` links, unresolved `[TO BE CONFIRMED]` markers, unquantified NFRs, security/idempotency gaps, and ERD/API/RBAC/UML/BPMN defects.

## Bundled Resources (5-Component Standard)
- **16-Rule Review Rubric:** [references/review-rubric.md](./references/review-rubric.md) — Severity definitions (`Critical / Major / Minor`), strict `PASS / FAIL` thresholds, and the full self-contained `REV-01`..`REV-16` checklist covering BRD/SRS, UC/US, State/Activity/BPMN, ERD, API/Sequence, Screen/RBAC, and UAT traceability.
- **Review Report Template:** [templates/review-report-template.md](./templates/review-report-template.md) — Executive Verdict (`PASS / FAIL`), Defect Counts table, Traceability Summary matrix, and Severity-ranked Defect Log (`REV-xx`).
- **Traceability Auditor CLI:** [scripts/audit_spec_traceability.py](./scripts/audit_spec_traceability.py) — Deterministic scanner verifying `BR-xx` ↔ `FR-xx` ↔ `UC-xx`/`US-xx`/`TC-xx` coverage and `[TO BE CONFIRMED]` / `[CẦN XÁC NHẬN]` markers.

## When NOT to Use (Negative Routing)
- **Generating full UAT test suites, step-by-step `TC-xx` test scripts, and test data matrices from scratch** → use `ba-uat-test-suite` (`ba-spec-reviewer` audits specification quality and `TC-xx` coverage rather than authoring full test packs).
- **Authoring a net-new BRD or SRS from discovery notes** → use `ba-brd-writer` / `ba-srs-writer`.
- **Writing new 13-field Use Case Specifications (`UC-xx`) or Agile User Stories (`US-xx`)** → use `ba-usecase-spec` or `ba-user-story`.
- **Modeling new UML State/Activity diagrams, ERDs, or REST API specs** → use `ba-uml-state-activity`, `ba-erd-data-model`, or `ba-api-integration-spec`.

## Workflow

1. **Run Deterministic Traceability Audit First (Whenever Markdown Specs Exist):**
   - Execute the bundled cross-artifact auditor across the specification folder or file set:
     ```bash
     python3 ./scripts/audit_spec_traceability.py <spec_dir_or_md_files...>
     ```
   - Pass `--require-tc` when auditing UAT readiness (enforces `TC-xx` coverage for every `FR-xx`), or `--allow-tbc` only during early draft reviews.
   - When PlantUML State Diagrams (`.puml`) or BPMN Draw.io (`.drawio`) artifacts are also present, inspect them for unreachable/dead-end states (`REV-09`) and cross-Pool Sequence Flow violations (`REV-11`)—running sibling validators from `ba-uml-state-activity` or `ba-bpmn-architect` if installed.

2. **Audit Every Artifact Against the 16-Rule Checklist (`REV-01`..`REV-16`):**
   - **Core Governance (`REV-01..REV-06`):** Bidirectional traceability (`BR` ↔ `FR` ↔ `UC/US`), PII encryption + financial `Idempotency-Key` + Maker–Checker, zero open `[TO BE CONFIRMED]` markers in sign-off baselines, quantified `NFR-xx` metrics, App vs. Ops scope separation, and valid RACI accountability.
   - **Behavioral & Process Models (`REV-07..REV-12`):** Use Case `Trigger` vs `Pre-Condition` and `4a` vs `E1` flows, Agile INVEST/BDD `Given/When/Then` quality, dead-end-free State Machines, balanced Activity Swimlanes, valid BPMN Pool/Message Flows, and consistent ubiquitous glossary naming.
   - **Data, Integration, UI & UAT (`REV-13..REV-16`):** ERD PK/FK/audit/PII rules (`REV-13`), API error taxonomy + async Sequence failure branches (`REV-14`), 5-state UI screens + Role × Action RBAC matrix (`REV-15`), and `TC-xx` UAT coverage (`REV-16`).

3. **Issue Executive Verdict & Severity-Ranked Defect Report:**
   - Format output strictly using [templates/review-report-template.md](./templates/review-report-template.md).
   - Apply the deterministic **Pass / Fail Rule** from [references/review-rubric.md](./references/review-rubric.md):
     - **PASS:** `0 Critical` defects **AND** `<= 2 Major` defects (with documented owner & target ETA).
     - **FAIL (Rework Required):** `>= 1 Critical` defect **OR** `>= 3 Major` defects.

- **Static Config / Schema (`assets/`):** [review-rubric-config.json](./assets/review-rubric-config.json) — Machine-readable PASS/FAIL gate & severity rubric config.

## Anti-Patterns & Guardrails
- **NEVER issue a vague "looks good overall" review:** Every verdict must cite exact file/section locations and rule IDs (`REV-01`..`REV-16`).
- **NEVER grant a `PASS` sign-off verdict to specifications containing unresolved `[TO BE CONFIRMED]` markers**, orphan Must-Have `FR-xx` items, or unquantified NFRs.
- **NEVER silently invent business policies when suggesting a fix:** Propose structural fixes and explicitly mark missing business policy decisions as `[TO BE CONFIRMED]` for Product/Compliance sign-off.
- **NEVER skip running `./scripts/audit_spec_traceability.py`** when `.md` specification files exist in the workspace.

## Expected Deliverables
1. **Executive Verdict (`PASS` / `FAIL`)** with exact `Critical / Major / Minor` defect counts following [templates/review-report-template.md](./templates/review-report-template.md).
2. **Cross-Artifact Traceability Summary** backed by [scripts/audit_spec_traceability.py](./scripts/audit_spec_traceability.py).
3. **Severity-Ranked Defect Log (`REV-xx`)** with concrete remediation steps and re-audit exit criteria.
