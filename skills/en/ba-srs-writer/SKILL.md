---
name: ba-srs-writer
description: >-
  Author an ISO/IEC/IEEE 29148 Software Requirements Specification (SRS) or Enterprise
  Functional Specification Document (FSD) that translates business requirements (FR-xx, BR-xx)
  into deterministic system specifications (SYS-xx), system context interfaces, calculation
  and rounding formulas, decision tables, batch/cron job schedules (CRON-xx), concurrency
  controls, and quantified RTO/RPO non-functional requirements. Trigger when users ask to
  "write SRS", "create FSD", "functional specification", "system requirements specification",
  "batch job spec", or bridge BRD requirements into engineering-ready specs.
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: \"1.1.0\"
  category: technical-design
  sdlc_phase: phase-3-functional-spec
---

# BA SRS / Enterprise FSD Writer (ISO/IEC/IEEE 29148)

## Purpose & Context
Bridges high-level Business Requirements Documents (`BRD`: `OBJ-xx`, `BR-xx`, `FR-xx`) and developer execution by producing an unambiguous, verifiable **Software Requirements Specification (SRS / Enterprise FSD)**. Every business capability is decomposed into atomic system behaviors (`SYS-xx`) covering input/processing/output contracts, deterministic financial formulas, decision tables, scheduled background jobs (`CRON-xx`), session/concurrency locks, and measurable recovery targets (`RTO`, `RPO`).

### When NOT to Use (Negative Routing)
- **Executive scope, business KPIs, or MoSCoW function lists without technical behavior:** Route to `ba-brd-writer` or `ba-stakeholder-scope`.
- **Interactive actor-by-step dialog flows (`Main Flow / Alternative / Exception`):** Route to `ba-usecase-spec`.
- **Pixel/wireframe screen layouts, 5 UI states, and field-level regex masks:** Route to `ba-screen-ui-spec`.
- **3NF database schemas, Crow's Foot `.puml` diagrams, and column encryption catalogs:** Route to `ba-erd-data-model`.
- **OpenAPI 3.1 YAML contracts, JSON field mappings, and HTTP sequence diagrams:** Route to `ba-api-integration-spec`.
- **Role-permission matrices, Maker–Checker SoD, and WORM audit log schemas:** Route to `ba-rbac-audit-spec`.

## Input Discovery Gate
Before authoring, inspect the provided BRD, meeting notes, or domain policies for:
1. **Upstream Traceability IDs:** `FR-xx` and `BR-xx` identifiers to anchor every `SYS-xx` specification.
2. **External System Boundaries:** Upstream/downstream systems (Core Banking, Payment Gateway, OCR/eKYC, ERP, SMS/ZNS Gateway) and ownership boundaries.
3. **Calculation & Cut-Off Rules:** Fee/interest formulas, rounding modes (e.g., `HALF_EVEN` vs. `HALF_UP`), currency precision, and end-of-day (EOD) settlement cut-off times.
4. **Operational & Recovery Targets:** Peak throughput (`TPS`/`CCU`), latency percentiles (`p95`/`p99`), `RTO`, and `RPO`.

**Zero-Hallucination Rule:** Never invent tax rates, fee percentages, rounding modes, EOD cut-off clocks, or SLA commitments. Generate the structural specification using [templates/srs-template.md](./templates/srs-template.md) and mark every unverified parameter explicitly as `[TO BE CONFIRMED]` with a specific question for Product, Finance, or Infrastructure stakeholders.

## Workflow

1. **Establish System Context & External Interfaces:**
   - Start from [templates/srs-template.md](./templates/srs-template.md) and apply the ISO/IEC/IEEE 29148 decomposition criteria in [references/ieee29148-srs-rules.md](./references/ieee29148-srs-rules.md).
   - Map all external interfaces (`EXT-xx`): protocol (`HTTPS REST`, `gRPC`, `SFTP`, `Kafka`), direction (`Inbound`/`Outbound`), payload format, authentication scheme (`mTLS`, `OAuth2`, `HMAC-SHA256`), and timeout/circuit-breaker ownership. Clarifying system boundaries upfront prevents hidden integration scope during sprint execution.

2. **Decompose `FR-xx` into Atomic, Testable `SYS-xx` Specifications:**
   - Every `SYS-xx` statement must follow the **Trigger → Precondition → Deterministic System Action → Postcondition / Error State** pattern and cite at least one upstream `FR-xx` (and `BR-xx` where applicable).
   - Why: A single `FR` (e.g., *"Allow customer to open an eKYC account"*) hides 5–10 distinct backend responsibilities (ID tampering check, facial liveness threshold, AML/sanctions screening, CIF provisioning, welcome notification). Splitting into atomic `SYS-xx` units ensures 1:1 QA testability and clean microservice ownership.

3. **Specify Decision Tables & Deterministic Calculation Formulas:**
   - Replace multi-branch prose (`if/else` paragraphs) with complete **Decision Tables** where every combination of condition stubs maps to a deterministic outcome.
   - For monetary, fee, tax, interest, or loyalty point logic, define explicit algebraic formulas, intermediate scale (`DECIMAL(19,6)`), final storage scale (`DECIMAL(19,4)` or `DECIMAL(19,0)` for VND), and rounding mode (`ROUND_HALF_UP` / `ROUND_HALF_EVEN`). Ambiguous floating-point math causes penny-drift reconciliation breaks at EOD.

4. **Define Batch, Cron & Reconciliation Jobs (`CRON-xx`):**
   - Document every scheduled or asynchronous sweep job (`CRON-xx`) with:
     - **Schedule & Timezone:** Explicit cron expression + IANA timezone (e.g., `0 30 23 * * * Asia/Ho_Chi_Minh`).
     - **Cut-Off Window & Data Watermark:** Exact transaction timestamp boundary (`created_at < T_cutoff`) so late-arriving records are never double-counted or skipped.
     - **Distributed Lock & Idempotency:** Leader lock (`Redis Redlock` / `SELECT FOR UPDATE SKIP LOCKED` / advisory lock) and safe re-run semantics if a pod crashes mid-batch.
     - **Retry, Dead-Letter & Alerting:** Max retries, backoff interval, poison-record isolation, and PagerDuty/Slack alert threshold.

5. **Lock Down Concurrency, Session & Quantified NFRs (`RTO` / `RPO`):**
   - Specify session TTL, idle timeout, concurrent device policy, and optimistic (`version` column) vs. pessimistic locking (`FOR UPDATE NOWAIT`) on shared balances or inventory slots.
   - Quantify `NFR-xx` across latency (`p95`, `p99`), throughput (`TPS`), availability (`99.95%`), **Recovery Time Objective (`RTO`)**, and **Recovery Point Objective (`RPO`)**. Reference [references/worked-example-ekyc-srs.md](./references/worked-example-ekyc-srs.md) for concrete FinTech benchmarks.

6. **Run Deterministic SRS Validation:**
   - Execute [scripts/validate_srs_doc.py](./scripts/validate_srs_doc.py) against the generated SRS Markdown file (use `--allow-tbc` during early discovery drafts; run without flags before baseline sign-off) and fix all reported traceability, cron, or NFR gaps.

- **Static Config / Schema (`assets/`):** [srs-cron-rto-config.json](./assets/srs-cron-rto-config.json) — IEEE 29148 Cron job & DR (RTO/RPO) preset config.

## Anti-Patterns & Guardrails
- **NEVER orphan a `SYS-xx` requirement:** Every `SYS-xx` must trace upward to an approved `FR-xx`; unlinked system specs represent gold-plating or undocumented scope creep.
- **NEVER use `FLOAT` or unspecified rounding in financial formulas:** Always state exact decimal precision, currency unit, and tie-breaking rounding rule.
- **NEVER define a `CRON-xx` job as *"runs nightly"*:** Always specify exact cron syntax, timezone, cut-off watermark, distributed lock, idempotency key, and failure alert channel.
- **NEVER accept qualitative NFR prose** (*"high availability"*, *"real-time performance"*, *"near-zero data loss"*): Require explicit numeric metrics including `RTO` and `RPO`.
- **NEVER embed UI pixel layouts or raw SQL DDL inside the SRS:** Keep the SRS focused on system-level functional/non-functional contracts and delegate screen wireframes and physical schemas to downstream Phase 4 skills.

## Expected Deliverables
1. **ISO/IEC/IEEE 29148 SRS / Enterprise FSD Document** structured per [templates/srs-template.md](./templates/srs-template.md) and passing [scripts/validate_srs_doc.py](./scripts/validate_srs_doc.py).
2. **Requirements Traceability Matrix (`FR-xx` ↔ `BR-xx` ↔ `SYS-xx` ↔ `CRON-xx`)** and itemized `[TO BE CONFIRMED]` log.
3. **Downstream Phase 4 Handoff:**
   - Screen layouts & field validations → `ba-screen-ui-spec`
   - RBAC permissions, Maker–Checker SoD & audit logs → `ba-rbac-audit-spec`
   - Logical/Physical 3NF ERD & Data Dictionary → `ba-erd-data-model`
   - OpenAPI 3.1 contracts, field mappings & sequence diagrams → `ba-api-integration-spec`
