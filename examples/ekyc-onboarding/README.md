# Example Showcase: Digital Bank eKYC Onboarding (EN)

This showcase demonstrates a complete **Input → Agent Skills → Verified Banking Spec Pack** workflow for retail digital banking eKYC onboarding with OCR/liveness verification, AML/sanctions screening, Maker–Checker manual review, and core-banking account opening.

## 1. Raw Stakeholder Input (Prompt)

> "Design an end-to-end Digital Bank eKYC Onboarding flow for our mobile app and Back-Office Ops Portal. New customers scan national ID + liveness selfie, get screened against AML/PEP lists, and either auto-approve or route to Maker–Checker manual review (strict Separation of Duties) before opening a bank account. Enforce idempotent API retries, monetary precision, audit trails, and deliver Strategy, Business Case, BRD, SRS, BPMN 2.0 Draw.io, ERD, Sequence, Lifecycle, Use Cases, UAT, and Solution Evaluation."

## 2. How to Reproduce / Verify

```bash
# 1. Generate the domain-grounded banking blueprint
python3 scripts/itba.py blueprint "digital banking eKYC onboarding" -p "eKYC Core"

# 2. Score and audit cross-artifact traceability
python3 scripts/itba.py score examples/ekyc-onboarding/
python3 scripts/itba.py audit examples/ekyc-onboarding/

# 3. Export RTM, Jira/Linear backlog, or offline HTML portal
python3 scripts/itba.py rtm examples/ekyc-onboarding/ -o /tmp/ekyc-rtm.md
python3 scripts/itba.py portal examples/ekyc-onboarding/ -o /tmp/ekyc-portal.html
```

## 3. Generated Output Artifacts

| File | Producing Skill | Purpose |
|---|---|---|
| [strategy-analysis.md](./strategy-analysis.md) | `ba-strategy-analysis` | Current vs. future state, BACCM & readiness |
| [business-case.md](./business-case.md) | `ba-business-case-value` | ROI, NPV, Payback & Build vs. Buy options |
| [brd.md](./brd.md) | `ba-brd-writer` | Traceable objectives, business rules, MoSCoW scope & NFRs |
| [srs.md](./srs.md) | `ba-srs-writer` | IEEE 29148 system requirements & field-level validation |
| [use-cases.md](./use-cases.md) | `ba-usecase-spec` | Detailed actor flows, alternate & exception paths |
| [process.drawio](./process.drawio) | `ba-bpmn-architect` | Editable BPMN 2.0 swimlane diagram (mxGraphModel XML) |
| [api-sequence.puml](./api-sequence.puml) | `ba-api-integration-spec` | PlantUML sequence diagram with idempotency & error flows |
| [erd.puml](./erd.puml) | `ba-erd-data-model` | 3NF Crow's Foot ERD with strict precision & PII tags |
| [lifecycle.puml](./lifecycle.puml) | `ba-uml-state-activity` | Onboarding application state machine |
| [uat-cases.md](./uat-cases.md) | `ba-uat-test-suite` | Positive, negative & Maker–Checker UAT suite |
| [solution-evaluation.md](./solution-evaluation.md) | `ba-solution-evaluation` | Post-launch KPI & value realization review |
