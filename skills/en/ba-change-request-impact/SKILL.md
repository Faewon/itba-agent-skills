---
name: ba-change-request-impact
description: >-
  Author formal post-baseline Change Requests (CR-xx) with As-Specified (Before) vs. Proposed
  (After) diffs, a 6-Layer Technical & Business Impact Assessment (Business Rules, BRD/SRS Scope,
  UI/RBAC, Database ERD & Migration, API & Partners, UAT Regression & Effort/Timeline), Affected
  Artifact Version Bumps, and Change Control Board (CCB) dispositions verified by
  scripts/validate_cr_impact.py. Use when asked for "change request", "CR spec", "impact analysis",
  "scope change assessment", or "post-sign-off change".
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: \"1.1.0\"
  category: change-governance
  sdlc_phase: phase-7-change-governance
---

# BA Change Request (`CR-xx`) & 6-Layer Impact Analysis Architect

## Purpose & Context
Protects signed-off project baselines from uncontrolled scope creep—replacing informal chat requests and silent spec overwrites with a formal **Change Request (`CR-xx`)** containing an exact **As-Specified (Before) vs. Proposed (After) Diff**, a **6-Layer Ripple-Effect Impact Assessment**, an **Affected Artifact Version Bump Manifest**, and a structured **Change Control Board (CCB) Decision** verified by [scripts/validate_cr_impact.py](./scripts/validate_cr_impact.py).

A seemingly "5-minute UI dropdown tweak" mid-sprint regularly triggers unbudgeted database `ALTER TABLE` backfills, mobile app backwards-compatibility breaks, third-party API renegotiations, and UAT regression reruns.

### When NOT to Use (Negative Routing)
- **Authoring a greenfield BRD before initial baseline sign-off** → Use `ba-brd-writer`.
- **Comparing legacy operational processes against target state during project discovery** → Use `ba-gap-ooa`.
- **Logging production code bugs where implemented behavior deviates from the already signed-off spec** → File a QA Defect (`Bug`), not a `CR-xx`!

## Input Discovery Gate
Before drafting `CR-xx`, verify:
1. **Baseline Reference** (which signed-off BRD/SRS version, `FR-xx`, or `BR-xx` is being altered, and whether this is a genuine scope/rule change vs. a code bug).
2. **Business / Regulatory Driver & Urgency** (compliance deadline, revenue impact, or UX enhancement).
3. **Current Delivery Stage** (In Design, Mid-Sprint Build, In UAT, or Live in Production—determines data backfill and API versioning cost!).

If engineering effort estimates or downstream partner impacts are pending Tech Lead input, generate the complete `CR-xx` pack from [templates/change-request-template.md](./templates/change-request-template.md) and tag open estimates as `[TO BE CONFIRMED]`—**never silently edit a v1.0 signed-off BRD/SRS in place without a `CR-xx` audit trail**.

## Workflow

1. **Classify Request Type & Capture Exact Before vs. After Diff:**
   - First confirm **Bug vs. Change Request** per [references/cr-6-layer-impact-rules.md](./references/cr-6-layer-impact-rules.md).
   - Document side-by-side **`As-Specified (Current Baseline)`** vs. **`Proposed (Target Change)`** citing exact `BR-xx`, `FR-xx`, `SCR-xx`, and `API-xx` IDs in [templates/change-request-template.md](./templates/change-request-template.md).

2. **Execute the Mandatory 6-Layer Impact Assessment:**
   - Evaluate every layer explicitly (write `No Impact — Verified` when unaffected, never omit a layer!):
     1. **Layer 1 — Business & Compliance Rules (`BR-xx`):** Legal/AML/Risk review, fee/tax accounting impact.
     2. **Layer 2 — Scope, BRD/SRS & Process (`FR-xx`, `SYS-xx`, BPMN):** Added/modified/retired requirements and batch jobs (`CRON-xx`).
     3. **Layer 3 — UI Screens, Wireframes & RBAC (`SCR-xx`):** Form validations, 5 UI states, Maker–Checker SoD permissions, notifications (`EVT-xx`).
     4. **Layer 4 — Database Schema (`ERD`) & Historical Data Backfill:** New/nullable columns, enum expansions, zero-downtime `ALTER TABLE`, and how existing production rows are migrated/defaulted.
     5. **Layer 5 — API Contracts & External Partners (`API-xx`):** Breaking vs. non-breaking JSON changes, old mobile app version compatibility, partner SLA changes.
     6. **Layer 6 — QA/UAT Regression (`TC-xx`), Effort & Schedule:** New/invalidated test cases, person-day breakdown (`BA + FE + BE + Mobile + QA`), and Go-Live date delta.
   - Review the complete banking CR walkthrough in [references/worked-example-ekyc-cr.md](./references/worked-example-ekyc-cr.md).

3. **List Affected Artifact Version Bumps & CCB Recommendation:**
   - Enumerate every baseline document that will bump version (`v1.0 -> v1.1`) *only after* CCB approval.
   - Present objective CCB options: **`APPROVE (Include in Current Release)`**, **`DEFER (Move to Phase 2 / Next Release)`**, or **`REJECT`**.

4. **Self-Healing CR Completeness Check:**
   - Run [scripts/validate_cr_impact.py](./scripts/validate_cr_impact.py):
     ```bash
     python3 scripts/validate_cr_impact.py <path-to-cr.md>
     ```
   - Fix any missing Before/After diff, skipped impact layer, missing version-bump manifest, or missing CCB disposition.

- **Static Config / Schema (`assets/`):** [cr-impact-layers-config.json](./assets/cr-impact-layers-config.json) — 6-layer CR impact matrix & CCB disposition config.

## Anti-Patterns & Guardrails
- **NEVER overwrite a signed-off baseline BRD/SRS silently**—always link revisions (`v1.1`) to an approved `CR-xx` ID in the Document Revision History.
- **NEVER disguise a new stakeholder feature wish as a QA "Bug"** to bypass CCB effort/timeline review.
- **NEVER assess only UI effort while ignoring existing DB row backfill and older mobile app API compatibility.**
- **NEVER leave an impact layer blank**—explicitly write `None (Verified)` if a layer has zero ripple effect.

## Expected Deliverables
1. **Formal Change Request & 6-Layer Impact Analysis (`CR-xx`)** following [templates/change-request-template.md](./templates/change-request-template.md).
2. **Deterministic Validator Pass (`0` errors)** from [scripts/validate_cr_impact.py](./scripts/validate_cr_impact.py).
3. **Next Step Handoff:** Once CCB signs `APPROVE`, update affected specs (`ba-brd-writer`, `ba-srs-writer`, `ba-erd-data-model`, `ba-api-integration-spec`, `ba-uat-test-suite`) with incremented version numbers.
