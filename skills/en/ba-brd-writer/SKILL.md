---
name: ba-brd-writer
description: >-
  Trigger on "write BRD", "business requirements", "function list", "MoSCoW", "viết BRD", "đặc
  tả yêu cầu nghiệp vụ". Author a traceable ITBA Business Requirements Document (BRD) linking
  OBJ-xx objectives to BR-xx Business Rules, channel-split FR-xx Functional Requirements (MoSCoW
  <=70% Must ceiling, Customer App vs. Ops Portal), quantified NFR-xx metrics, and Security/Data
  Integrity gates.
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: "1.1.0"
  category: business-analysis
  sdlc_phase: phase-2-analysis
---

# BA BRD Writer (ITBA Standard)

## Purpose & Context
Transforms elicitation notes, stakeholder/scope artifacts, or raw problem statements into a traceable **Business Requirements Document (BRD)** linking Business Objectives (`OBJ-xx`) to Business Rules (`BR-xx`), Functional Requirements (`FR-xx`), and quantified Non-Functional Requirements (`NFR-xx`).

### Bundled Resources (5-Component Kit)
- **BRD Document Template:** [templates/brd-template.md](./templates/brd-template.md)
- **NFR Quantification & MoSCoW Playbook:** [references/brd-nfr-moscow.md](./references/brd-nfr-moscow.md)
- **Industry Compliance & Security Guardrails:** [references/domain-guardrails.md](./references/domain-guardrails.md)
- **Deterministic Validator:** [scripts/validate_brd.py](./scripts/validate_brd.py)

## When NOT to Use (Negative Routing)
- **Do NOT use** for screen-level UI field validation tables, API payload schemas, or technical system specs → use `ba-srs-writer` or `ba-usecase-spec`.
- **Do NOT use** to write sprint-ready Agile User Stories with Given/When/Then Acceptance Criteria → use `ba-user-story`.
- **Do NOT use** to summarize raw, unconfirmed workshop transcripts → run `ba-meeting-minutes` first to establish confirmed `DEC-xx` baselines.
- **Do NOT use** to draw BPMN 2.0 swimlane `.drawio` XML workflows → use `ba-bpmn-architect`.

## Workflow

1. **Discovery Gate (Input Completeness Check):**
   - Verify whether **Business Objectives (`OBJ-xx`)**, **Key Stakeholders**, and **In-Scope / Out-of-Scope** are present.
   - If any input is missing, still generate the full BRD structure from [templates/brd-template.md](./templates/brd-template.md) and mark missing facts as `[TO BE CONFIRMED]` — **never invent KPIs, SLAs, or policies**.

2. **Author All 7 Core BRD Sections:**
   - Follow [templates/brd-template.md](./templates/brd-template.md): Executive Summary & `OBJ-01..` → Scope (In/Out, split **Customer App vs. Ops Portal**) → Key Stakeholders → **Business Rules (`BR-01..`)** → **Functional Requirements (`FR-01..`, MoSCoW)** → **Non-Functional Requirements (`NFR-01..`, quantified)** → Assumptions, Security Pushback Notes & Open Questions.

3. **Strictly Separate `BR`, `FR`, and `NFR`:**
   - **`BR-xx` (Business Rule):** Mandatory business/regulatory constraints (e.g., *"Applicants under 18 cannot open an eKYC account"*).
   - **`FR-xx` (Functional Requirement):** System capabilities explicitly tagged by channel (`App` vs. `Ops Portal`) and **MoSCoW** priority (`Must / Should / Could / Won't`), keeping `Must <= 70%` of FR rows.
   - **`NFR-xx` (Non-Functional Requirement):** Performance, concurrency, availability, security, and data integrity — **must include measurable metrics** per [references/brd-nfr-moscow.md](./references/brd-nfr-moscow.md).

4. **Security & Data Integrity Gate (Domain Guardrails):**
   - Cross-check incoming requests against [references/domain-guardrails.md](./references/domain-guardrails.md) (e.g., rejecting requests allowing staff to collect KYC ID photos via external chat apps to upload on Ops Portal, unencrypted PII, or financial APIs lacking `Idempotency Key`).
   - Document unsafe stakeholder requests under **Security Risks & Pushback Notes** alongside a compliant alternative rather than blindly adding them to `FR-xx`.

5. **Deterministic Validation Loop:**
   - When writing the BRD to a Markdown file, run the validator before delivery:
     ```bash
     python3 ./scripts/validate_brd.py <path/to/brd.md>
     ```
   - Resolve missing `OBJ-/BR-/FR-/NFR-` IDs, MoSCoW `Must` inflation (`>70%`), or unquantified NFRs until exit code is `0`.

- **Static Config / Schema (`assets/`):** [brd-moscow-nfr-config.json](./assets/brd-moscow-nfr-config.json) — MoSCoW ceiling (<=70%) & quantified NFR benchmark config.

## Anti-Patterns & Guardrails
- **NEVER write vague NFRs** like *"fast, secure, user-friendly"* — quantify every `NFR-xx` (`p95 < 1.0s`, `1,000 CCU`, `>= 99.9%` uptime, `RPO <= 15 min`, `RTO <= 2h`, `TLS 1.3` / `AES-256`, `Idempotency Key`).
- **NEVER tag >70% of FR rows as `Must`:** Rebalance secondary features into `Should`, `Could`, or `Won't` to prevent MVP scope inflation.
- **NEVER mix Ops Portal back-office workflows** (*Verify → Approve*, RBAC, Audit Logs) into the Customer App list.
- **NEVER omit traceable IDs (`OBJ-xx`, `BR-xx`, `FR-xx`, `NFR-xx`)** required for downstream RTM cross-checks.
- **NEVER fabricate regulatory thresholds or SLA commitments:** Tag unconfirmed targets with `[TO BE CONFIRMED]`.

## Expected Deliverables
1. **Complete BRD** adhering to [templates/brd-template.md](./templates/brd-template.md) and verified by [scripts/validate_brd.py](./scripts/validate_brd.py).
2. **Security / Data Integrity Audit Notes & Open Questions (`[TO BE CONFIRMED]`)**.
3. **Next Step Handoff:** Proceed to `ba-gap-ooa`, `ba-bpmn-architect`, `ba-srs-writer`, or `ba-usecase-spec`.

### BABOK v3 Classification & Prioritization Reference
- Apply the **4-Tier BABOK Requirements Classification Schema (`OBJ / STK / FR / NFR / TRN`)**, **8 Prioritization Bases (`10.33`)**, and **13 NFR Categories (`10.30`)** documented in [references/babok-req-schema-prioritization.md](./references/babok-req-schema-prioritization.md).
