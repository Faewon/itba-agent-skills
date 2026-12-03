---
name: ba-api-integration-spec
description: >-
  Author enterprise REST & Webhook API Integration Specifications (API-xx), OpenAPI 3.1 contracts,
  Source-to-Target Field Mapping tables (null/default & transformation logic), HTTP + Domain Error
  Catalogs, resilience rules (Idempotency-Key, timeouts, exponential backoff, HMAC webhooks), and
  PlantUML Sequence Diagrams verified by scripts/validate_sequence_puml.py. Use when asked for
  "API spec", "integration mapping", "sequence diagram", "openapi contract", or "webhook spec".
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: \"1.1.0\"
  category: technical-design
  sdlc_phase: phase-4-technical-design
---

# BA API Contract, Field Mapping & Sequence Diagram Architect

## Purpose & Context
Bridges functional specs (`SRS` / `UC-xx`) and database schemas (`ERD`) into developer-ready **REST / Webhook API Integration Contracts (`API-xx`)**, **OpenAPI 3.1 YAML stubs**, **Source-to-Target Field Mapping Matrices**, **HTTP + Domain Error Catalogs**, and **PlantUML Sequence Diagrams** verified by [scripts/validate_sequence_puml.py](./scripts/validate_sequence_puml.py).

Most production integration incidents occur not on HTTP `200 OK`, but when third-party fields arrive `null`, clients double-tap `POST` on flaky mobile networks without an `Idempotency-Key`, or upstream timeouts lack a deterministic fallback state.

### When NOT to Use (Negative Routing)
- **Designing 3NF database tables, PK/FK constraints, or Data Dictionaries** → Use `ba-erd-data-model`.
- **Modeling internal lifecycle states (`Draft -> Approved`) of a single business object** → Use `ba-uml-state-activity`.
- **Modeling cross-organization business workflows in BPMN 2.0 (`.drawio`)** → Use `ba-bpmn-architect`.
- **Authoring one-time Legacy-to-Target ETL migration mappings and Go-Live cutover plans** → Use `ba-data-migration-cutover`.

## Input Discovery Gate
Before authoring the API specification, verify:
1. **Integration Direction & Protocol** (Inbound vs. Outbound, Sync REST vs. Async Webhook/Queue, Auth scheme `OAuth2/mTLS/HMAC`).
2. **Partner / Upstream Payload Documentation & SLA** (timeout ceiling, rate limit, retry window).
3. **State-Mutation & Financial Safety Rules** (whether `POST`/`PUT` mutates money/applications requiring `Idempotency-Key`).

If vendor payload docs, SLA timeouts, or error codes are incomplete, scaffold the contract from [templates/api-spec-template.md](./templates/api-spec-template.md) and [templates/openapi-template.yaml](./templates/openapi-template.yaml), tagging unknowns as `[TO BE CONFIRMED]`—**never invent third-party endpoint URLs or cryptographic header names**.

## Workflow

1. **Define Endpoint Contract, Auth & Idempotency Headers (`API-xx`):**
   - Document `Method`, `Path` (`/api/v1/...`), `Auth Scope`, `Rate Limit`, and `SLA Timeout` using [templates/api-spec-template.md](./templates/api-spec-template.md) and [references/api-mapping-resilience-rules.md](./references/api-mapping-resilience-rules.md).
   - Mandate `Idempotency-Key` (`UUIDv4`, `24h` TTL) on all state-mutating `POST` / financial / onboarding endpoints—*why:* prevents duplicate charges or duplicate accounts when mobile/gateway retries after a read timeout.
   - Generate a companion OpenAPI 3.1 contract stub from [templates/openapi-template.yaml](./templates/openapi-template.yaml).

2. **Author the Source-to-Target Field Mapping Matrix:**
   - Map every request and response attribute explicitly: `JSON Path | Type & Format | Required? | Validation / Enum | Null / Default Rule | Transformation Logic | Target DB Table.Column`.
   - Explicitly specify string trimming, timezone normalization (`ISO-8601 UTC`), monetary string/decimal encoding (e.g., `"150000.00"` fixed-point string in JSON rather than binary float), and PII log-masking rules.

3. **Specify HTTP + Domain Error Catalog & Resilience Rules:**
   - Cover standard failure modes (`400`, `401`, `403`, `404`, `409` idempotency payload conflict, `422` `BR-xx` domain rule violation, `429` rate limit, `502`/`504` partner timeout) with deterministic `error_code` enums and client retry eligibility (`Retryable: Yes/No`).
   - For async webhooks, specify **HMAC-SHA256 signature verification**, timestamp replay window (`<= 300s`), and idempotent `event_id` deduplication.
   - Study the complete eKYC OCR integration walkthrough in [references/worked-example-ekyc-ocr-api.md](./references/worked-example-ekyc-ocr-api.md).

4. **Model & Validate the PlantUML Sequence Diagram:**
   - Author a `.puml` sequence diagram from [templates/sequence-template.puml](./templates/sequence-template.puml) showing `alt` (success vs. validation error vs. timeout fallback) and `opt` (idempotency cache hit) fragments.
   - Run [scripts/validate_sequence_puml.py](./scripts/validate_sequence_puml.py) and fix any unclosed `alt`/`opt`/`loop` blocks or mismatched `activate`/`deactivate` lifelines until exit code `0`:
     ```bash
     python3 scripts/validate_sequence_puml.py <path-to-sequence.puml>
     ```

- **Static Config / Schema (`assets/`):** [http-error-catalog.json](./assets/http-error-catalog.json) — Standard HTTP/Domain error catalog & webhook security config.

## Anti-Patterns & Guardrails
- **NEVER document only the `200 OK` JSON sample**—always include the Field Mapping table (with `null` behavior) and `4xx`/`5xx` Error Catalog.
- **NEVER encode monetary amounts as JSON floating-point numbers** where IEEE-754 precision loss matters—use fixed-point decimal strings (`"1250000.00"`) + ISO-4217 `currency` or minor integer units.
- **NEVER retry non-idempotent `POST` calls blindly** without an `Idempotency-Key` header.
- **NEVER log raw PII, OTPs, `Authorization` tokens, or card PANs** in API Gateway / service debug logs.
- **NEVER ship unvalidated Sequence `.puml` files** with unclosed `alt`/`opt` blocks.

## Expected Deliverables
1. **API Integration Specification (`API-xx`)** following [templates/api-spec-template.md](./templates/api-spec-template.md).
2. **OpenAPI 3.1 Contract Stub (`.yaml`)** based on [templates/openapi-template.yaml](./templates/openapi-template.yaml).
3. **Validated PlantUML Sequence Diagram (`.puml`)** passing [scripts/validate_sequence_puml.py](./scripts/validate_sequence_puml.py).
4. **Next Step Handoff:** Hand off `API-xx` error & concurrency cases to `ba-uat-test-suite` (`TC-xx`) and audit with `ba-spec-reviewer`.
