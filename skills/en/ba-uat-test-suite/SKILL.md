---
name: ba-uat-test-suite
description: >-
  Use when asked for "UAT test cases", "UAT plan", "test scenarios", "RTM traceability", or "UAT
  sign-off". Author an enterprise User Acceptance Testing (UAT) Test Plan, 6-category UAT Test
  Cases (TC-xx: Happy Path, Alternative, Negative, Boundary Value Analysis, RBAC/SoD Permission,
  Concurrency / Idempotency), Test Data Matrix, bi-directional Requirements Traceability Matrix
  (OBJ -> BR -> FR -> UC/US -> TC), and UAT Sign-Off Pack verified by
  scripts/validate_uat_coverage.py.
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: "1.1.0"
  category: quality-governance
  sdlc_phase: phase-6-qa-governance
---

# BA UAT Test Plan, 6-Category Test Cases & End-to-End RTM Builder

## Purpose & Context
Governs **Solution Evaluation & User Acceptance Testing (UAT)** before production release—combining **UAT Entry/Exit Criteria**, **6-Category Test Cases (`TC-xx`)**, a **Masked Test Data Matrix**, a **Bi-Directional Requirements Traceability Matrix (`OBJ -> BR -> FR -> UC/US -> TC`)**, and a formal **UAT Sign-Off Pack** verified deterministically by [scripts/validate_uat_coverage.py](./scripts/validate_uat_coverage.py).

UAT fails in real projects when test scripts only walk the sunny-day Happy Path—missing `min-1`/`max+1` boundary values, Maker–Checker self-approval blocks, and double-click `Idempotency-Key` race conditions that immediately break in production.

### When NOT to Use (Negative Routing)
- **Auditing BRD/SRS/UML/BPMN specifications for defects *before* engineering starts** → Use `ba-spec-reviewer`.
- **Writing agile User Stories (`US-xx`) with sprint-level BDD `Given/When/Then` criteria** → Use `ba-user-story`.
- **Designing post-ETL Legacy-to-Target SQL balance reconciliation & Go-Live cutover steps** → Use `ba-data-migration-cutover`.

## Input Discovery Gate
Before generating the UAT Test Suite, verify:
1. **Baseline Requirements & Rules** (`FR-xx`, `BR-xx`, `UC-xx`/`US-xx`, screen validations, and API error codes).
2. **UAT Sandbox Constraints** (mock vs. live partner OTP/OCR/payment gateways, test user accounts per RBAC role).
3. **Sign-Off Governance** (Business Owner, Compliance/Risk, Operations, and QA approvers).

If sandbox endpoints or defect SLA targets are unconfirmed, populate [templates/uat-test-suite-template.md](./templates/uat-test-suite-template.md) and tag open items as `[TO BE CONFIRMED]` (pass `--allow-tbc` during draft validation; resolve `100%` before final sign-off).

## Workflow

1. **Define UAT Scope, Environment & Hard Entry/Exit Gates:**
   - Specify **Entry Criteria** (e.g., `100%` SIT executed, `0` Blocker/Critical SIT defects open, UAT test accounts & mock gateways provisioned) and **Exit Criteria** (`100%` `Must` `FR-xx` cases `PASS`, `0` Critical & `0` Major open UAT defects) per [references/uat-bva-rtm-rules.md](./references/uat-bva-rtm-rules.md).

2. **Build the Bi-Directional RTM (`OBJ -> BR -> FR -> UC/US -> TC`):**
   - Map every in-scope `FR-xx` and `BR-xx` to concrete `TC-xx` identifiers in the RTM table of [templates/uat-test-suite-template.md](./templates/uat-test-suite-template.md)—*why:* guarantees zero orphan requirements slip into Go-Live untested.

3. **Design `TC-xx` Cases Across All 6 Mandatory Risk Categories:**
   - Every feature module must go beyond Happy Path:
     1. **Happy Path (Positive):** Standard end-to-end STP or normal completion.
     2. **Alternative Flow:** Valid secondary business route (e.g., manual review escalation -> 4-eyes approval).
     3. **Negative / Validation:** Invalid input format, expired OTP, insufficient balance, partner timeout fallback.
     4. **Boundary Value Analysis (BVA):** Exact `min - 1`, `min`, `max`, `max + 1` thresholds on age, limits, fees, and retry counters (e.g., `17y 364d` vs. `18y 0d`; attempt `#3` vs. `#4`).
     5. **RBAC & Segregation of Duties (SoD):** Unauthorized role access + Maker attempting to self-approve own transaction (`403`).
     6. **Concurrency & Idempotency:** Double-click submit / parallel duplicate `Idempotency-Key` requests creating at most `1` record/debit.
   - Review the complete banking UAT suite in [references/worked-example-ekyc-uat.md](./references/worked-example-ekyc-uat.md).

4. **Prepare Synthetic Test Data & Sign-Off Pack:**
   - Never use real customer production PII in UAT; define synthetic test personas, account states, and Defect Triage SLAs (`Critical / Major / Minor`), followed by the Stakeholder Sign-Off table.

5. **Self-Healing UAT Coverage Check:**
   - Run [scripts/validate_uat_coverage.py](./scripts/validate_uat_coverage.py) against the UAT document (and optional upstream `brd.md`):
     ```bash
     python3 scripts/validate_uat_coverage.py <uat-suite.md> [brd.md]
     ```
   - Fix any untested `FR-xx`, missing Negative/Boundary categories, missing Entry/Exit or Sign-off sections, or unresolved `[TO BE CONFIRMED]` markers.

- **Static Config / Schema (`assets/`):** [uat-6-categories-config.json](./assets/uat-6-categories-config.json) — 6-category UAT coverage, BVA offsets & defect SLA config.

## Anti-Patterns & Guardrails
- **NEVER deliver a Happy-Path-only UAT script**—always include Negative, Boundary (`min-1`/`min`/`max`/`max+1`), RBAC/SoD, and Concurrency/Idempotency cases.
- **NEVER use unmasked production customer PII** (real CCCD, phone numbers, emails — risk of sending real SMS/emails to live customers!).
- **NEVER write vague expected results** like *"System works properly"* or *"Shows error"*—specify exact target state, DB/ledger effect, and error code/message.
- **NEVER sign off UAT while Critical/Major defects or `[TO BE CONFIRMED]` items remain open.**

## Expected Deliverables
1. **Complete UAT Test Plan, RTM, 6-Category `TC-xx` Suite & Sign-Off Pack** following [templates/uat-test-suite-template.md](./templates/uat-test-suite-template.md).
2. **Deterministic Coverage Pass (`0` errors)** from [scripts/validate_uat_coverage.py](./scripts/validate_uat_coverage.py).
3. **Next Step Handoff:** Pair with `ba-data-migration-cutover` for Go-Live smoke checks or `ba-change-request-impact` if UAT uncovers post-baseline scope changes (`CR-xx`).
