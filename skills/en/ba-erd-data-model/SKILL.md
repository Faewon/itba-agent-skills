---
name: ba-erd-data-model
description: >-
  Design Third-Normal-Form (3NF) Logical Entity-Relationship Diagrams in PlantUML Crow's Foot
  notation and author enterprise Data Dictionaries (PK/FK/UK, associative junction tables for M:N,
  DECIMAL(19,4) monetary precision, PII encryption/masking, Soft Delete vs. immutable append-only
  ledgers) verified by scripts/validate_erd_puml.py. Use when asked for "ERD", "data model",
  "database schema", "data dictionary", or "entity relationship diagram".
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: \"1.1.0\"
  category: technical-design
  sdlc_phase: phase-4-technical-design
---

# BA Logical ERD & Enterprise Data Dictionary Designer

## Purpose & Context
Translates domain objects (`OOA`) and business rules (`BR-xx`) into a **3NF Logical/Physical Entity-Relationship Diagram (PlantUML Crow's Foot)** paired with a rigorous **Enterprise Data Dictionary**—backed by a deterministic graph & type validator ([scripts/validate_erd_puml.py](./scripts/validate_erd_puml.py)) that catches missing Primary Keys, orphan entities, unresolved Many-to-Many relationships, and floating-point money bugs before DBA/Backend review.

### When NOT to Use (Negative Routing)
- **Identifying high-level Actors vs. Domain Objects from business workflows before schema design** → Use `ba-gap-ooa`.
- **Modeling lifecycle state transitions (`Draft -> Approved -> Rejected`) of a single entity** → Use `ba-uml-state-activity`.
- **Authoring legacy-to-target ETL field mappings (`MAP-xx`) and Go-Live cutover plans** → Use `ba-data-migration-cutover`.
- **Writing diagnostic SQL queries or BI KPI report specs (`RPT-xx`)** → Use `ba-sql-analytics-report`.

## Input Discovery Gate
Before designing the ERD and Data Dictionary, verify:
1. **Core Domain Entities & Cardinality Rules** (e.g., can one customer hold multiple active wallets? Can an order have multiple vouchers?).
2. **Financial, Regulatory & PII Constraints** (currencies, precision scale, PII columns requiring encryption at rest, audit retention).
3. **Deletion & Mutability Policy** (soft-deletable master records vs. immutable append-only financial/audit tables).

If cardinality thresholds, retention periods, or encryption standards are missing, scaffold the schema using [templates/erd-template.puml](./templates/erd-template.puml) and [templates/data-dictionary-template.md](./templates/data-dictionary-template.md), marking unconfirmed constraints as `[TO BE CONFIRMED]`—**never guess business cardinality or silently allow `FLOAT` on money**.

## Workflow

1. **Normalize Entities to 3NF & Resolve `M:N` Relationships:**
   - Map each persistent `Object` into a singular `snake_case` entity following [references/erd-data-dictionary-rules.md](./references/erd-data-dictionary-rules.md).
   - Declare a surrogate Primary Key (`* <entity>_id : UUID <<PK>>` or `BIGINT <<PK>>`) above the `--` separator in every entity block.
   - Decompose every Many-to-Many (`M:N`) business association into an explicit **associative junction entity** (`||--o{ junction }o--||`) carrying its own PK/composite UK and relationship timestamps.

2. **Enforce Enterprise Financial, PII & Lifecycle Column Standards:**
   - **Monetary & Rate Precision:** Always specify fixed-point `DECIMAL(19,4)` (or `NUMERIC(19,4)`) alongside an explicit ISO-4217 `currency_code : CHAR(3)` column—*why:* binary `FLOAT`/`DOUBLE` cannot represent `0.10` exactly and corrupts ledger balances.
   - **PII Classification & Searchability:** Tag sensitive columns (`national_id`, `phone`, `email`, `bank_account`) with encryption (`AES-256-GCM`) plus a deterministic `HMAC-SHA256` blind-index column when exact-match lookup is required.
   - **Soft Delete vs. Append-Only Mutability:** Use `deleted_at : TIMESTAMPTZ` for master/config entities; prohibit `UPDATE`/`DELETE` on financial ledger and `audit_log` tables (correct errors via compensating reversal entries).
   - Review the complete banking schema in [references/worked-example-ekyc-erd.md](./references/worked-example-ekyc-erd.md).

3. **Author the Companion Data Dictionary:**
   - Populate [templates/data-dictionary-template.md](./templates/data-dictionary-template.md) documenting `Column`, `SQL Type`, `Key/Index`, `Nullable`, `Default`, `Allowed Values / FK Target`, `PII Security Class`, and `Business Rule Mapping`.

4. **Self-Healing ERD Validation Loop:**
   - Save the PlantUML diagram to a `.puml` file and run [scripts/validate_erd_puml.py](./scripts/validate_erd_puml.py):
     ```bash
     python3 scripts/validate_erd_puml.py <path-to-erd.puml>
     ```
   - Fix any missing PK, undeclared relationship endpoint, orphan entity, unresolved `M:N` connector, or `FLOAT`/`DOUBLE` monetary column until exit code `0`.

- **Static Config / Schema (`assets/`):** [sql-type-mapping.json](./assets/sql-type-mapping.json) — Cross-DBMS SQL type matrix & PII encryption config.

## Anti-Patterns & Guardrails
- **NEVER use `FLOAT`, `REAL`, or `DOUBLE` on monetary columns** (`amount`, `balance`, `fee`, `price`, `total`)—always use `DECIMAL(19,4)`.
- **NEVER leave direct Many-to-Many Crow's Foot connectors (`}o--o{`, `}|--|{`)** in a logical/physical ERD without an associative junction table.
- **NEVER model UI screens, external actors, or transient API DTOs as database entities.**
- **NEVER hard-delete financial transactions, KYC records, or audit trails**—use `Soft Delete` (`deleted_at`) or immutable reversal entries.
- **NEVER omit Foreign Key indexes** on high-volume child tables (`transactions`, `order_items`, `audit_logs`).

## Expected Deliverables
1. **Validated PlantUML Crow's Foot ERD (`.puml`)** structured from [templates/erd-template.puml](./templates/erd-template.puml) and passing [scripts/validate_erd_puml.py](./scripts/validate_erd_puml.py).
2. **Enterprise Data Dictionary (`.md`)** structured from [templates/data-dictionary-template.md](./templates/data-dictionary-template.md) with `[TO BE CONFIRMED]` flags for open retention/PII rules.
3. **Next Step Handoff:** Feed entities and column specs into `ba-api-integration-spec`, `ba-sql-analytics-report`, or `ba-data-migration-cutover`.
