---
name: ba-release-readiness-training
description: >-
  Author Go-Live Operational Readiness Review (ORR-xx) checklists, phased Canary
  and Feature Flag rollout plans with kill-switch rollback, Role-Based SOPs and
  End-User Training packs, Hypercare War-Room L1/L2/L3 support escalation SLAs,
  and Go/No-Go sign-off packs. Use when preparing production launch readiness,
  operational handover, or end-user enablement. Do NOT use for ETL data cutover
  mapping (use ba-data-migration-cutover) or UAT test cases (use ba-uat-test-suite).
license: MIT
compatibility: Designed for AI coding agents supporting the agentskills.io 5-component specification
metadata:
  author: itba-agent-skills
  version: \"1.1.0\"
  language: en
  category: business-analysis
---

# Release Readiness, SOP, Training & Hypercare Plan (`ORR-xx`)

## When NOT to Use This Skill
- For legacy ETL field mapping and `0.00` balance cutover reconciliation -> use `ba-data-migration-cutover`.
- For UAT test cases and RTM sign-off -> use `ba-uat-test-suite`.
- For post-launch 90-day Balanced Scorecard ROI evaluation -> use `ba-solution-evaluation`.

## Input Discovery Gate
Confirm: (1) target Go-Live window & rollout cohorts, (2) affected user/Ops roles needing SOPs/training, (3) Hypercare duration (`14–30 days`), and (4) Go/No-Go decision owners. Mark missing inputs `[TO BE CONFIRMED]`.

## Execution Workflow
1. **Build Operational Readiness Review (`ORR-xx`):** Use [references/orr-hypercare-sop-guide.md](./references/orr-hypercare-sop-guide.md) and [assets/orr-readiness-checklist.json](./assets/orr-readiness-checklist.json) to cover monitoring, runbooks, access provisioning, DR verification, and business sign-off.
2. **Define Phased Rollout, Feature Flags & Kill-Switch:** Populate [templates/release-readiness-template.md](./templates/release-readiness-template.md) with Canary percentages (`5% -> 25% -> 100%`), automated rollback triggers, and kill-switch owner.
3. **Specify Role-Based SOPs, Training & Hypercare L1/L2/L3 SLAs:** Map every role's SOP & hands-on certification gate plus Hypercare war-room response SLAs (see [references/worked-example-ekyc-golive-orr.md](./references/worked-example-ekyc-golive-orr.md)).
4. **Deterministic Validation Gate:**
   ```bash
   python3 ./scripts/validate_release_readiness.py <path/to/release-readiness.md>
   ```

## Anti-Patterns & Guardrails
- **NEVER launch 100% Big-Bang without a Feature Flag / Kill-Switch rollback trigger** for high-traffic customer flows.
- **NEVER skip Ops & Help Desk SOP training** — untested L1 teams flood engineering during Hypercare.
- **NEVER leave Hypercare escalation without quantified response/resolution SLAs** (`P1 <= 15 min`).
- **NEVER invent release dates or owner names:** mark unconfirmed items `[TO BE CONFIRMED]`.

## Deliverables
1. Verified Release Readiness, SOP & Hypercare Plan (`ORR-xx`) passing [scripts/validate_release_readiness.py](./scripts/validate_release_readiness.py).
