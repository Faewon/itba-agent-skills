---
name: ba-data-migration-cutover
description: >-
  Author an end-to-end Data Migration & Go-Live Cutover Specification including Migration Scope
  (active vs. archive), Source-to-Target Data Mapping Specification (DMS), Data Cleansing & Quarantine
  rules, Pre/Post-ETL Count & Financial Sum Reconciliation (0.00 variance), and a minute-by-minute
  Cutover & Rollback Runbook (Data Freeze, Go/No-Go gate, Point of No Return). Use when asked for
  "data migration spec", "source to target mapping", "cutover plan", "ETL reconciliation", or "go-live rollback".
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: \"1.1.0\"
  category: data-migration
  sdlc_phase: phase-5-data-cutover
---

# BA Data Migration Mapping, Reconciliation & Cutover Runbook

## Purpose & Context
Governs the high-risk transition from legacy databases to target platforms—combining a field-level **Source-to-Target Data Mapping Specification (DMS)**, **Legacy Data Cleansing & Quarantine Rules**, **Zero-Variance Financial Reconciliation**, and a minute-by-minute **Go-Live Cutover & Rollback Runbook**.

Replacings core banking, wallet, ERP, or CRM systems rarely fail because the new UI crashes; they fail at 03:00 AM on Go-Live Sunday because legacy `NULL`/duplicate records break target constraints, accrued balances drift by cents, or the team hits sunrise with no tested Rollback Point of No Return.

### When NOT to Use (Negative Routing)
- **Writing standalone BI/operational dashboard specs (`RPT-xx`, `KPI-xx`) or routine `T+1` settlement SQL unrelated to system migration** -> Use `ba-sql-analytics-report`.
- **Analyzing As-Is vs. To-Be functional capability gaps or domain class models (`OOA`)** -> Use `ba-gap-ooa`.
- **Assessing post-baseline Change Requests (`CR-xx`) across signed-off specs** -> Use `ba-change-request-impact`.

## Input Discovery Gate
Before authoring the migration and cutover specification, verify:
1. **Legacy & Target Schemas** (entity list, primary/unique keys, character encodings, enum dictionaries, and historical record volume).
2. **Retention & Cut-Off Policy** (which active vs. closed/dormant historical records migrate to live Target OLTP vs. Cold Archive).
3. **Maintenance Window & Continuity Constraints** (maximum allowable downtime, upstream partner queues, and Finance sign-off owners).

If schemas, dirty-data statistics, or downtime windows are incomplete, generate the structured plan from [templates/migration-cutover-template.md](./templates/migration-cutover-template.md) and tag unverified parameters as `[TO BE CONFIRMED]`—**never invent default dummy PII values or assume financial rounding tolerances above `0.00`**.

## Workflow

1. **Bound Migration Scope, Strategy & Dependency Load Order:**
   - Define the cutover approach (`Big-Bang Maintenance Window`, `Phased Cohort/Branch Wave`, or `Dual-Write Parallel Run`) using [references/migration-reconciliation-cutover.md](./references/migration-reconciliation-cutover.md).
   - Separate **In-Scope Live OLTP Population** (e.g., all `ACTIVE`/`FROZEN` accounts + accounts `CLOSED` within 24 months) from **Cold Archive Population** (`> 24 months` closed).
   - Enforce strict **Foreign-Key Load Sequence**: `Reference/GL Codes -> Customer CIF Master -> Account/Wallet -> Hold/Lien Locks -> Unsettled Open Orders`.
   - *Why:* Loading child balances before deduplicating parent CIFs creates orphan balances or foreign-key batch aborts mid-cutover.

2. **Author Field-Level Source-to-Target Data Mapping (`MAP-xx`) & Cleansing (`CLN-xx`):**
   - Populate the DMS table in [templates/migration-cutover-template.md](./templates/migration-cutover-template.md) for every target column: `Source Table.Col + Type`, `Target Table.Col + Type/Constraint`, `Transformation / Enum Translation`, and `Null / Dirty-Data Handling`.
   - Define explicit **Pre-Cutover Cleansing vs. Quarantine Rules (`CLN-xx`)**:
     - Never stuff dummy constants like `'000000000000'` into `UNIQUE` National ID or phone columns (breaks on the second dirty row!). Use explicit nullable flags (`kyc_reverify_required = TRUE`) or route corrupt non-financial drafts to an auditable `etl_quarantine` table.

3. **Specify 3-Tier Pre/Post-ETL Reconciliation (`REC-xx`):**
   - Require automated SQL reconciliation gates before unlocking channels:
     - **Tier 1 (Completeness Count):** `Source_In_Scope_Count = Target_Loaded_Count + Quarantined_Approved_Count` (`unexplained variance = 0`).
     - **Tier 2 (Financial Control Totals):** Group by `currency_code`, `product_code`, and `account_status` comparing `SUM(CAST(principal_balance AS DECIMAL(18,2)))`, `SUM(hold_amount)`, and `SUM(accrued_interest)`. **Mandatory variance tolerance = `0.00`**.
     - **Tier 3 (Golden Sample & Hash Check):** Verify end-to-end UI/API rendering on 20–50 stratified accounts (VIP, frozen, negative/overdraft, multi-currency).
   - Study the complete CASA migration walkthrough in [references/worked-example-account-migration.md](./references/worked-example-account-migration.md).

4. **Build the Minute-by-Minute Go-Live Cutover & Rollback Runbook (`CUT-xx`):**
   - Specify exact timestamps (with timezone), owner roles, and verification commands across 5 gates:
     1. **Data Freeze & Drain:** Block legacy customer/ops writes, drain in-flight message queues/webhooks, and run Legacy Pre-ETL Snapshot.
     2. **ETL Execution:** Extract, transform, load, and rebuild sequences/indexes.
     3. **Reconciliation & Smoke UAT:** Execute `REC-01..03` and business smoke tests.
     4. **Formal Go / No-Go Decision & Point of No Return (PoNR):** Hard clock deadline (e.g., `04:00 UTC+07:00`) requiring Finance + Business + IT Lead sign-off *before* opening public traffic.
     5. **Rollback / Backout Execution:** Exact steps to repoint DNS/API Gateway back to untouched Legacy if `No-Go` is called prior to PoNR, plus post-PoNR incident containment rules.

5. **Validate Completeness via Script:**
   - Run [scripts/validate_migration_plan.py](./scripts/validate_migration_plan.py) on the finished Markdown document:
     ```bash
     python3 scripts/validate_migration_plan.py <path-to-migration-cutover.md>
     ```
   - Fix any missing DMS mappings, cleansing rules, Count/Sum reconciliation checks, Data Freeze steps, Go/No-Go gates, or Rollback procedures.

- **Static Config / Schema (`assets/`):** [reconciliation-gates-config.json](./assets/reconciliation-gates-config.json) — Zero-variance reconciliation gates & cutover buffer config.

## Anti-Patterns & Guardrails
- **NEVER allow non-zero financial balance variance (`> 0.00`) during migration:** Even a `1 VND` / `$0.01` ledger mismatch without a signed accounting adjustment voucher fails statutory audit.
- **NEVER migrate into Production without at least 1 full-volume Dress Rehearsal (Mock Run)** to measure real ETL throughput against the maintenance window.
- **NEVER overwrite or mutate the Legacy Source Database during ETL extraction:** Legacy must remain pristine and read-only during Freeze so instant Rollback remains possible up to the Point of No Return.
- **NEVER forget database sequence/auto-increment resets** (`MAX(id) + 1` or UUIDv7) on Target tables after bulk-loading legacy IDs.
- **NEVER schedule Go/No-Go at 100% of the maintenance window:** Reserve at least `45–60 minutes` before morning business open to execute Rollback & smoke-test Legacy if `No-Go` is triggered.

## Expected Deliverables
1. **Data Migration & Cutover Runbook** following [templates/migration-cutover-template.md](./templates/migration-cutover-template.md) (`Scope`, `DMS Mapping Table`, `Cleansing Rules`, `Count & Sum Reconciliation`, `Cutover Timeline`, `Go/No-Go & Rollback Plan`).
2. **Deterministic Validator Pass (`0` errors)** from [scripts/validate_migration_plan.py](./scripts/validate_migration_plan.py).
3. **Next Step Handoff:** Pair with `ba-sql-analytics-report` for detailed reconciliation SQL scripts and `ba-uat-test-suite` for post-migration UAT smoke test cases (`TC-xx`).
