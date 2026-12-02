# BA Diagnostic SQL Patterns & BI / Operational Reporting Governance Rules

## 1. Four Core Diagnostic SQL Patterns Every ITBA Must Master

### Pattern 1: Orphan Record Detection (`LEFT JOIN ... IS NULL`)
- **Use Case:** Detect child transactions referencing non-existent parent CIFs, settlement records missing gateway orders, or accounts missing mandatory KYC profiles.
- **Why NOT `NOT IN`:** In ANSI SQL, `WHERE child.parent_id NOT IN (SELECT id FROM parent)` evaluates to `UNKNOWN` (returning `0` rows!) whenever `parent.id` contains even a single `NULL`. Always use `LEFT JOIN ... WHERE p.id IS NULL` or `NOT EXISTS`.

### Pattern 2: Exact Duplicate Detection (`ROW_NUMBER() OVER (PARTITION BY ...)`)
- **Use Case:** Identify double-charged orders, duplicate National ID profiles, or retried webhook events lacking idempotency enforcement.
- **Rule:** Partition by the **natural business key** (`national_id`, `idempotency_key`, or `partner_txn_ref`) and order deterministically (`ORDER BY created_at ASC, id ASC`) so Operations knows which record (`rn = 1`) is canonical vs. duplicate (`rn > 1`).

### Pattern 3: Null, Completeness & Stuck-Status Aging Profiling
- **Use Case:** Pre-migration data readiness or incident triage (e.g., how many `PENDING` disbursements have been stuck `> 30 minutes`?).
- **Rule:** Combine single-pass conditional aggregation (`SUM(CASE WHEN ... THEN 1 ELSE 0 END)`) with mandatory date-partition bounds (`WHERE created_at >= ... AND created_at < ...`) to avoid scanning multi-year historical partitions.

### Pattern 4: Two-Sided Financial Reconciliation (Pre-Aggregated CTEs + `DECIMAL`)
- **Use Case:** Reconcile Channel Order Table vs. Core Ledger Postings vs. External Partner Settlement File (`T+1`).
- **Rule:**
  1. Normalize timestamps to the **exact business settlement timezone** (e.g., `AT TIME ZONE 'Asia/Ho_Chi_Minh'`).
  2. Aggregate each source to `1 row per reconciliation key` (e.g., `settlement_date + txn_ref`) in separate CTEs *before* joining—preventing `1:N` fan-out inflation.
  3. Cast amounts to `DECIMAL(18,2)` (or `DECIMAL(19,4)` for FX/interest), wrap nullable sums in `COALESCE(..., 0.00)`, and classify breaks into `MISSING_IN_LEDGER`, `MISSING_IN_PARTNER`, `AMOUNT_MISMATCH`, or `STATUS_MISMATCH`.

---

## 2. Mandatory Specification Checklist for `RPT-xx` & `KPI-xx`

Every BI dashboard widget or operational export specification must lock 7 non-negotiable attributes:

| # | Attribute | Ambiguous Spec (Causes Bugs) | Production-Grade ITBA Specification |
| :-: | :--- | :--- | :--- |
| 1 | **Metric Formula & Zero-Divide Guard** | *"Success rate = successful / total"* | `ROUND(100.0 * COUNT(CASE WHEN status = 'SETTLED' THEN 1 END) / NULLIF(COUNT(CASE WHEN status IN ('SETTLED','FAILED') THEN 1 END), 0), 2)` — excludes `DRAFT` and internal test merchants. |
| 2 | **Timestamp Anchor** | *"Filter by transaction date"* | Filter strictly on `posting_date` (Core accounting date), NOT `created_at` (submission timestamp) or `updated_at` (mutable row touch). |
| 3 | **Cut-Off Window & Timezone** | *"Daily T+1 report"* | Snapshot locked daily at `00:30 UTC+07:00` covering `posting_date` `00:00:00.000` to `23:59:59.999 UTC+07:00` after Core EOD batch `JOB_EOD_GL` completes. |
| 4 | **Data Source & Lag SLA** | *"Query production DB"* | Read from `analytics_replica` (`T+0` operational queue, lag `<= 60s`) or `dwh_gold.fact_settlement` (`T+1` certified Finance sign-off). |
| 5 | **Precision & Rounding** | *"Show amount in VND / USD"* | `DECIMAL(18,0)` for VND, `DECIMAL(18,2)` for USD; `HALF_UP` rounding applied **after** summation so summary card equals `SUM(detail rows)` with `0.00` variance. |
| 6 | **RBAC & PII Masking** | *"Ops and Finance can view"* | `Branch_Ops` sees own `branch_code` only with masked `national_id` (`079******412`); `Finance_Recon` sees all branches, unmasked GL account, masked customer phone. |
| 7 | **Pagination & Export Ceiling** | *"Allow Export to Excel"* | UI table paginated (`50 rows/page`); synchronous `.xlsx`/`.csv` export capped at `<= 10,000 rows` and `<= 31 days`; larger exports queued asynchronously with audit log `AUD_RPT_EXPORT`. |

---

## 3. Fatal SQL & BI Anti-Patterns to Reject During BA Review

1. **Floating-Point Money (`FLOAT` / `REAL` / `DOUBLE`):** IEEE-754 binary floats cannot represent `0.01` exactly; summing 1,000,000 fee rows drifts by several dollars/thousand VND. Enforce `DECIMAL`/`NUMERIC` or integer minor units.
2. **Fan-Out Joins (`orders JOIN order_items JOIN payments`):** Summing `orders.total_amount` after joining multi-row child tables multiplies order totals by item count $\times$ payment attempt count.
3. **Timezone Drift at Midnight:** Storing `TIMESTAMPTZ` in `UTC` while filtering `WHERE DATE(created_at) = '2026-05-01'` without converting to `Asia/Ho_Chi_Minh` misclassifies all `00:00–06:59` local transactions into `2026-04-30`.
4. **Mutable History in `T+1` Regulatory Reports:** Querying live mutable `status` columns for historical monthly reports causes last month's signed-off numbers to change silently when chargebacks occur this month; require immutable ledger postings or daily snapshot tables.

---

## BABOK v3 Extensions: Data Mining (BABOK 10.14) & Metrics/KPIs (10.28)
- **Data Mining (`10.14`):** Structure analytical datasets clearly across descriptive (profiling/anomalies), diagnostic (root-cause drill-down), and predictive use cases; validate data hygiene before modelling.
- **Metrics & KPIs (`10.28`):** Every KPI must satisfy the 5 BABOK Indicator criteria: **Clear**, **Relevant**, **Economical**, **Adequate**, and **Quantifiable** (exact numerator/denominator, `NULLIF`, cut-off, timezone, rounding).
