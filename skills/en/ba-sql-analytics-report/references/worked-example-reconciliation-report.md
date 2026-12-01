# Worked Example: QR Payment Settlement Reconciliation Report & Diagnostic SQL

- **Project Name:** Napas 24/7 Instant QR Acquiring & Core Ledger Reconciliation
- **Version:** `v1.0`
- **Author (BA):** Senior Payments & Data ITBA
- **Target Consumers:** Finance Settlement Team (`FIN-RECON`), Payment Operations (`PAY-OPS`)

---

## 1. Operational Report & KPI Catalogue (`RPT-xx` / `KPI-xx`)

### `RPT-01`: Daily Acquiring Settlement Reconciliation Report
- **Business Purpose:** Identify transaction-level and control-total discrepancies between Merchant Acquiring Gateway (`acquiring_txn`), Core Banking GL Postings (`core_gl_entries`), and Switching Partner EOD Clearing File (`partner_clearing_eod`).
- **Report Grain:** `1 row = 1 unique acquiring transaction reference (txn_ref)` having at least one leg in the target `settlement_date`.
- **Freshness & Cut-Off Window:**
  - **Mode:** `T+1` Certified EOD Snapshot.
  - **Accounting Window:** `00:00:00` to `23:59:59.999` in timezone `UTC+07:00` (`Asia/Ho_Chi_Minh`), governed by partner `clearing_date` / Core `posting_date`.
  - **Generation Schedule:** Triggered daily at `06:30 UTC+07:00` (after Partner `T+1` clearing file ingestion SLA at `06:00 UTC+07:00`).
- **Decimal & Rounding Policy:** All monetary columns stored and summed as `DECIMAL(18,2)`; fee calculations rounded `HALF_UP` to `2` decimal places for USD and `0` decimal places (`DECIMAL(18,0)`) for VND. Reconciliation variance tolerance = **`0.00`**.
- **Dimensions & Mandatory Filters:**
  - Mandatory: `settlement_date` (range `<= 31 days` synchronous UI; default `Yesterday T-1`).
  - Optional: `break_category` (`MATCHED`, `MISSING_IN_CORE`, `MISSING_IN_PARTNER`, `AMOUNT_MISMATCH`), `merchant_tier`, `channel_code`.
- **RBAC, PII Masking & Export Limits:**
  - `FIN-RECON` & `PAY-OPS`: Full visibility across merchants; payer account number masked as `******1234` in UI and CSV exports.
  - `MERCHANT-SUPPORT`: Restricted to assigned `merchant_id` scope; GL account codes hidden.
  - **Export Guardrail:** Synchronous CSV/XLSX export capped at `10,000 rows`; `10,001..500,000 rows` routed to async export queue with 24-hour signed URL and logged to `audit_report_exports` (`user_id`, `filter_json`, `row_count`, `exported_at`).

---

## 2. Formal KPI Definitions (`KPI-xx`)

| KPI ID | Metric Name | Exact Business & SQL Formula (`Numerator / Denominator`) | Cut-Off & Timezone | Precision & Rounding |
| :-: | :--- | :--- | :--- | :--- |
| `KPI-01` | Auto-Match Settlement Rate (%) | **Numerator:** Count of unique `txn_ref` in `settlement_date` where Gateway `SETTLED` net amount equals Core GL posted amount AND Partner clearing amount (`variance = 0.00`).<br>**Denominator:** `NULLIF` total unique `txn_ref` present in Gateway `SETTLED`, Core GL, or Partner Clearing for `settlement_date` (excluding sandbox `is_test_merchant = TRUE`). | `T+1` EOD (`00:00:00–23:59:59 UTC+07:00`) | `DECIMAL(5,2)` (`0.01%`, `HALF_UP`) |
| `KPI-02` | Net Unreconciled Value Exposure (VND) | **Formula:** `SUM(ABS(COALESCE(partner_amt, 0) - COALESCE(core_gl_amt, 0)))` cast as `DECIMAL(18,2)` across all rows where `break_category <> 'MATCHED'` within `settlement_date`. | `T+1` EOD (`UTC+07:00`) | `DECIMAL(18,0)` VND (`0` variance tolerance) |
| `KPI-03` | Stuck Pending QR Aging Count (`T+0`) | **Formula:** Count of `acquiring_txn` rows with `status = 'PENDING'` and `created_at < CURRENT_TIMESTAMP - INTERVAL '15 minutes'` inside the rolling 24h operational window. | `T+0` Near-Real-Time (`<= 60s` replica lag, `UTC+07:00`) | Integer (`COUNT`) |

---

## 3. Verified Read-Only Diagnostic & Reconciliation SQL

```sql
-- 1. Orphan Check: Gateway SETTLED transactions missing Core GL posting
SELECT
    t.txn_ref,
    t.merchant_id,
    CAST(t.gross_amount AS DECIMAL(18, 2)) AS gateway_amount,
    t.settled_at
FROM acquiring_txn AS t
LEFT JOIN core_gl_entries AS g
    ON t.txn_ref = g.external_txn_ref
    AND g.entry_direction = 'CREDIT'
WHERE t.settled_at >= TIMESTAMP '2026-05-01 00:00:00+07'
  AND t.settled_at <  TIMESTAMP '2026-05-02 00:00:00+07'
  AND t.status = 'SETTLED'
  AND t.is_test_merchant = FALSE
  AND g.external_txn_ref IS NULL
ORDER BY t.settled_at ASC
LIMIT 1000;

-- 2. Duplicate Check: Detect double-posted Core GL entries per external_txn_ref
WITH ranked_gl AS (
    SELECT
        g.gl_entry_id,
        g.external_txn_ref,
        CAST(g.posted_amount AS DECIMAL(18, 2)) AS posted_amount,
        g.posting_date,
        g.created_at,
        ROW_NUMBER() OVER (
            PARTITION BY g.external_txn_ref, g.entry_direction
            ORDER BY g.created_at ASC, g.gl_entry_id ASC
        ) AS rn
    FROM core_gl_entries AS g
    WHERE g.posting_date = DATE '2026-05-01'
      AND g.entry_direction = 'CREDIT'
)
SELECT
    gl_entry_id,
    external_txn_ref,
    posted_amount,
    posting_date,
    created_at,
    rn
FROM ranked_gl
WHERE rn > 1
ORDER BY external_txn_ref ASC, rn ASC
LIMIT 500;

-- 3. Three-Way T+1 Reconciliation Summary & Break Classification (RPT-01 / KPI-01 / KPI-02)
WITH gw AS (
    SELECT
        t.txn_ref,
        SUM(CAST(t.gross_amount AS DECIMAL(18, 2))) AS gw_amt
    FROM acquiring_txn AS t
    WHERE t.settled_at >= TIMESTAMP '2026-05-01 00:00:00+07'
      AND t.settled_at <  TIMESTAMP '2026-05-02 00:00:00+07'
      AND t.status = 'SETTLED'
      AND t.is_test_merchant = FALSE
    GROUP BY t.txn_ref
),
gl AS (
    SELECT
        g.external_txn_ref AS txn_ref,
        SUM(CAST(g.posted_amount AS DECIMAL(18, 2))) AS gl_amt
    FROM core_gl_entries AS g
    WHERE g.posting_date = DATE '2026-05-01'
      AND g.entry_direction = 'CREDIT'
    GROUP BY g.external_txn_ref
),
pt AS (
    SELECT
        p.partner_txn_ref AS txn_ref,
        SUM(CAST(p.clearing_amount AS DECIMAL(18, 2))) AS pt_amt
    FROM partner_clearing_eod AS p
    WHERE p.clearing_date = DATE '2026-05-01'
    GROUP BY p.partner_txn_ref
),
all_keys AS (
    SELECT txn_ref FROM gw
    UNION
    SELECT txn_ref FROM gl
    UNION
    SELECT txn_ref FROM pt
)
SELECT
    k.txn_ref,
    COALESCE(gw.gw_amt, CAST(0 AS DECIMAL(18, 2))) AS gateway_amount,
    COALESCE(gl.gl_amt, CAST(0 AS DECIMAL(18, 2))) AS core_gl_amount,
    COALESCE(pt.pt_amt, CAST(0 AS DECIMAL(18, 2))) AS partner_amount,
    COALESCE(pt.pt_amt, CAST(0 AS DECIMAL(18, 2)))
        - COALESCE(gl.gl_amt, CAST(0 AS DECIMAL(18, 2))) AS partner_vs_gl_variance,
    CASE
        WHEN gl.txn_ref IS NULL THEN 'MISSING_IN_CORE'
        WHEN pt.txn_ref IS NULL THEN 'MISSING_IN_PARTNER'
        WHEN gw.txn_ref IS NULL THEN 'MISSING_IN_GATEWAY'
        WHEN gw.gw_amt = gl.gl_amt AND gl.gl_amt = pt.pt_amt THEN 'MATCHED'
        ELSE 'AMOUNT_MISMATCH'
    END AS break_category
FROM all_keys AS k
LEFT JOIN gw ON k.txn_ref = gw.txn_ref
LEFT JOIN gl ON k.txn_ref = gl.txn_ref
LEFT JOIN pt ON k.txn_ref = pt.txn_ref
ORDER BY ABS(COALESCE(pt.pt_amt, 0) - COALESCE(gl.gl_amt, 0)) DESC, k.txn_ref ASC
LIMIT 5000;
```
