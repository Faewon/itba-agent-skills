# BI / OPERATIONAL REPORT & KPI SPECIFICATION

- **Project / Module:** `<Project Name>`
- **Document Version:** `v1.0 (Draft)`
- **Author (BA):** `<BA Name>`
- **Target Consumers:** `<Finance / Operations / Product / Executive>`

---

## 1. Report Overview & Governance (`RPT-xx`)

| Report ID | Report Title | Grain (1 Row Represents) | Freshness & Cut-Off Window | Timezone | Data Source |
| :-: | :--- | :--- | :--- | :---: | :--- |
| `RPT-01` | `<Operational / Recon Report Name>` | `<1 row per unique transaction / account / day>` | `T+1` EOD Snapshot at `00:30` (`00:00:00–23:59:59` `posting_date`) | `UTC+07:00` (`Asia/Ho_Chi_Minh`) | `<Read Replica / DWH Table [TO BE CONFIRMED]>` |

---

## 2. KPI & Metric Formula Dictionary (`KPI-xx`)

| KPI ID | Metric Name | Exact Formula (`Numerator / Denominator` & Exclusions) | Cut-Off & Timezone | Decimal & Rounding Rule |
| :-: | :--- | :--- | :--- | :--- |
| `KPI-01` | `<Primary Rate / Ratio KPI>` | **Numerator:** `<Exact SQL condition for numerator>`<br>**Denominator:** `NULLIF(<Exact denominator population>, 0)` — excludes `CANCELLED`, `REVERSED`, and internal test accounts. | `T+1` EOD (`UTC+07:00`) | `DECIMAL(5,2)`, `HALF_UP` (`0.01%`) |
| `KPI-02` | `<Total Settled / Variance Value>` | **Formula:** `SUM(CAST(COALESCE(settled_amount, 0) AS DECIMAL(18,2)))` for `status = 'SETTLED'` within `posting_date` window. | `T+1` EOD (`UTC+07:00`) | `DECIMAL(18,2)`, `HALF_UP` (Variance tolerance = `0.00`) |

---

## 3. Dimensions, Filters & Column Mapping

| Col # | UI Column Label | Source Table.Column | Transformation / Formatting Rule | PII Masking Rule |
| :-: | :--- | :--- | :--- | :--- |
| 1 | Transaction Date | `fact_txn.posting_date` | `YYYY-MM-DD` (`UTC+07:00`) | Public (Internal) |
| 2 | Reference ID | `fact_txn.txn_ref` | Exact string, indexed filter | Public (Internal) |
| 3 | Customer ID / Account | `dim_cust.account_no` | Mask middle digits for non-Finance roles | `******1234` |
| 4 | Settled Amount | `fact_txn.settled_amount` | `CAST(settled_amount AS DECIMAL(18,2))` | Role-restricted |

- **Mandatory Filter Guardrails:** `posting_date` range required (default: `T-1`, max synchronous UI query span: `31 days`).

---

## 4. RBAC Visibility, Export Limits & Audit Trail
- **Role-Level Access:**
  - `OPS_VIEWER`: Scoped to assigned `branch_code` / `channel_code`; PII fields masked.
  - `FINANCE_RECON`: Enterprise-wide scope; financial GL totals visible; PII fields masked on export unless explicitly approved (`[TO BE CONFIRMED]`).
- **CSV / XLSX Export Governance:**
  - Synchronous UI export ceiling: `<= 10,000 rows`.
  - Asynchronous background job (`10,001 .. 500,000 rows`): Generates encrypted download link expiring in `24 hours`.
  - Every export writes an immutable `REPORT_EXPORT` audit event (`actor_id`, `report_id`, `filters`, `row_count`, `timestamp`).

---

## 5. Reference Reconciliation / Report SQL

```sql
WITH daily_settled AS (
    SELECT
        t.posting_date,
        t.channel_code,
        COUNT(t.txn_ref) AS settled_count,
        SUM(CAST(COALESCE(t.settled_amount, 0) AS DECIMAL(18, 2))) AS total_settled_amount
    FROM fact_txn AS t
    WHERE t.posting_date >= DATE '2026-05-01'
      AND t.posting_date <= DATE '2026-05-31'
      AND t.status = 'SETTLED'
      AND t.is_test_account = FALSE
    GROUP BY t.posting_date, t.channel_code
)
SELECT
    posting_date,
    channel_code,
    settled_count,
    total_settled_amount
FROM daily_settled
ORDER BY posting_date DESC, channel_code ASC
LIMIT 1000;
```
