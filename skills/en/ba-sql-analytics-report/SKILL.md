---
name: ba-sql-analytics-report
description: >-
  Write production-safe BA Diagnostic & Reconciliation SQL queries (orphan detection, ROW_NUMBER
  duplicates, null/status profiling, DECIMAL ledger vs. transaction reconciliation) and author
  traceable BI / Operational Report & KPI Specifications (RPT-xx, KPI-xx) with exact numerator/denominator
  formulas, T+0/T+1 cut-off windows, timezones, HALF_UP rounding, RBAC masking, and export limits.
  Use when asked for "BA SQL query", "reconciliation SQL", "data profiling", "report specification",
  "BI dashboard spec", or "KPI formula definition".
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: \"1.1.0\"
  category: data-analytics
  sdlc_phase: phase-5-data-cutover
---

# BA Diagnostic SQL & BI / Operational Report Specification

## Purpose & Context
Equips IT Business Analysts to (1) write **read-only, deterministic diagnostic and financial reconciliation SQL** to uncover data anomalies before or after release, and (2) author unambiguous **Operational Report & BI KPI Specifications (`RPT-xx` / `KPI-xx`)** so Finance, Operations, and Data Engineering never compute conflicting numbers for the same metric.

Most BI and reconciliation defects happen not because engineers cannot write SQL, but because the BA left *"Daily Revenue"* or *"Active Rate"* undefined regarding reversed transactions, timezone cut-offs (`created_at` vs. `posting_date`), floating-point rounding drift, and PII export rules.

### When NOT to Use (Negative Routing)
- **Planning full legacy-to-target ETL data migration mappings, cleansing rules, and Go-Live cutover runbooks** -> Use `ba-data-migration-cutover`.
- **Writing high-level product/module Functional Requirements (`FR-xx`) without report/SQL detail** -> Use `ba-brd-writer`.
- **Designing UAT test suites (`TC-xx`) and end-to-end Requirements Traceability Matrices** -> Use `ba-uat-test-suite`.

## Input Discovery Gate
Before writing SQL queries or `RPT-xx` / `KPI-xx` specifications, verify:
1. **Source Schema & Grain** (table names, primary/foreign keys, status enum values, monetary column data types, and whether rows represent headers or line items).
2. **Accounting Cut-Off & Timezone Policy** (`T+0` real-time operational view vs. `T+1` EOD settled snapshot, exact cut-off clock, and business timezone such as `UTC+07:00`).
3. **Consumer Persona, PII Sensitivity & Export Volume** (who views the report, which columns require masking, and maximum CSV/Excel row counts).

If table schemas, status codes, or cut-off rules are missing, still produce the specification and parameterized SQL using [templates/report-spec-template.md](./templates/report-spec-template.md) and [templates/diagnostic-queries-template.sql](./templates/diagnostic-queries-template.sql), marking unconfirmed items as `[TO BE CONFIRMED]`—**never invent column names as confirmed truth or guess accounting exclusion rules**.

## Workflow

1. **Profile Source Data & Detect Anomalies with Safe Diagnostic SQL:**
   - Start from [templates/diagnostic-queries-template.sql](./templates/diagnostic-queries-template.sql) and apply the patterns in [references/ba-sql-and-bi-rules.md](./references/ba-sql-and-bi-rules.md):
     - **Orphan Detection:** `LEFT JOIN parent p ON c.parent_id = p.id WHERE p.id IS NULL` (safer than `NOT IN`, which silently returns zero rows if any `NULL` exists in the subquery).
     - **Duplicate Detection:** `ROW_NUMBER() OVER (PARTITION BY business_key ORDER BY created_at DESC)` to isolate duplicate CIFs, webhook retries, or double settlements.
     - **Null & Stuck-Status Profiling:** Aggregate `COUNT(*)` alongside `SUM(CASE WHEN col IS NULL THEN 1 ELSE 0 END)` bounded by an indexed date filter.
     - **Ledger vs. Transaction Reconciliation:** Pre-aggregate each side into CTEs at matching grain before joining, casting monetary sums strictly to `DECIMAL(18,2)` / `NUMERIC(19,4)` with `COALESCE(..., 0)`.
   - *Why:* Joining 1-to-many header and ledger-entry tables directly before `SUM()` causes fan-out multiplication that fabricates false reconciliation breaks.

2. **Specify Every Report (`RPT-xx`) & Metric (`KPI-xx`) Unambiguously:**
   - Author the specification using [templates/report-spec-template.md](./templates/report-spec-template.md):
     - **Exact Formula:** State both business prose and SQL logic (`Numerator / NULLIF(Denominator, 0)`), explicitly listing included/excluded statuses (e.g., exclude `REVERSED`, `CANCELLED`, sandbox/internal test accounts).
     - **Grain, Dimensions & Filter Rules:** Define what 1 row represents, mandatory date-range bounds (e.g., max `90 days` per synchronous query), and default sort order.
     - **Cut-Off Window, Freshness & Timezone:** Distinguish `T+0` operational dashboards (e.g., `<= 5 min` replica lag) from `T+1` Finance reconciliation snapshots (`00:15 UTC+07:00` post-Core EOD) and specify which timestamp governs inclusion (`settled_at` vs. `created_at`).
     - **Precision & Rounding (`HALF_UP`):** Mandate `DECIMAL` types, `HALF_UP` rounding to currency minor units (`0` decimals for VND/JPY, `2` decimals for USD), and cross-footing rules so detail rows sum to summary cards.

3. **Enforce RBAC Visibility, PII Masking & Export Guardrails:**
   - Document branch/merchant row-level security filters, PII masking rules (e.g., National ID `079******412`, phone `090****889`), synchronous CSV/Excel export ceilings (e.g., `<= 10,000 rows`), async background job thresholds (`> 10,000 rows` with expiring download link), and immutable export audit logs.
   - Reference [references/worked-example-reconciliation-report.md](./references/worked-example-reconciliation-report.md) for a complete Payment Gateway vs. Core Ledger specification.

4. **Lint SQL & Report Completeness Deterministically:**
   - Run [scripts/validate_sql_and_report.py](./scripts/validate_sql_and_report.py) against both `.md` specs and `.sql` files:
     ```bash
     python3 scripts/validate_sql_and_report.py <report-spec.md> <diagnostic-queries.sql>
     ```
   - Resolve every flagged `SELECT *` without `LIMIT`, `JOIN` missing `ON`/`USING`, `FLOAT`/`REAL` monetary cast, or `RPT-xx`/`KPI-xx` missing formula/cut-off/timezone metadata.

- **Static Config / Schema (`assets/`):** [kpi-cutoff-rounding-config.json](./assets/kpi-cutoff-rounding-config.json) — KPI cut-off, HALF_UP rounding & export guardrails config.

## Anti-Patterns & Guardrails
- **NEVER run `SELECT *` without `LIMIT` on raw transactional tables:** Unbounded full-table scans lock read I/O and crash operational replicas; project explicit columns and filter on indexed partition dates.
- **NEVER cast monetary columns or sums to `FLOAT`, `REAL`, or `DOUBLE PRECISION`:** Binary floating-point arithmetic (`0.1 + 0.2 != 0.3`) creates penny/cent discrepancies that fail financial audits; always use `DECIMAL` / `NUMERIC`.
- **NEVER write `JOIN` without an explicit `ON` or `USING` predicate** (accidental Cartesian product) or join two `1:N` detail tables before aggregating each side in a CTE.
- **NEVER use `NOT IN (SELECT nullable_col ...)` for orphan checks:** A single `NULL` in the subquery empties the entire result set; use `LEFT JOIN ... IS NULL` or `NOT EXISTS`.
- **NEVER leave KPI timezones or cut-off timestamps implicit:** Comparing `UTC` database timestamps against `UTC+07:00` partner settlement files shifts `00:00–06:59` transactions into the wrong accounting day.

## Expected Deliverables
1. **Report & KPI Specification (`RPT-xx`, `KPI-xx`)** adhering to [templates/report-spec-template.md](./templates/report-spec-template.md).
2. **Read-Only Diagnostic & Reconciliation SQL Pack** following [templates/diagnostic-queries-template.sql](./templates/diagnostic-queries-template.sql).
3. **Validator Clean Run (`0` errors)** from [scripts/validate_sql_and_report.py](./scripts/validate_sql_and_report.py).
4. **Next Step Handoff:** Feed reconciliation rules into `ba-data-migration-cutover` (if migrating legacy data) or convert `RPT-xx` / `KPI-xx` edge cases into `TC-xx` test cases in `ba-uat-test-suite`.
