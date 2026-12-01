-- ============================================================================
-- ITBA PRODUCTION-SAFE DIAGNOSTIC & RECONCILIATION SQL TEMPLATE PACK
-- Guardrails:
--   1. Read-only SELECT / WITH queries only (run on read-replica / staging).
--   2. Explicit column projection + indexed date window + LIMIT on row dumps.
--   3. Fixed-point DECIMAL(18,2) casts on all monetary sums (NEVER FLOAT/REAL).
--   4. Pre-aggregate each table in CTEs before joining to prevent 1:N fan-out.
-- ============================================================================

-- ----------------------------------------------------------------------------
-- 1. ORPHAN DETECTION (LEFT JOIN ... WHERE parent.id IS NULL)
-- Detects child transactions missing a valid parent master/account record.
-- ----------------------------------------------------------------------------
SELECT
    c.txn_id,
    c.account_id,
    c.status,
    CAST(c.amount AS DECIMAL(18, 2)) AS txn_amount,
    c.created_at
FROM transactions AS c
LEFT JOIN accounts AS p
    ON c.account_id = p.account_id
WHERE c.created_at >= TIMESTAMP '2026-05-01 00:00:00+07'
  AND c.created_at <  TIMESTAMP '2026-05-02 00:00:00+07'
  AND p.account_id IS NULL
ORDER BY c.created_at DESC
LIMIT 500;

-- ----------------------------------------------------------------------------
-- 2. DUPLICATE DETECTION (ROW_NUMBER() OVER (PARTITION BY business_key))
-- Isolates duplicate business keys or retried idempotency keys (rn > 1).
-- ----------------------------------------------------------------------------
WITH ranked_requests AS (
    SELECT
        r.request_id,
        r.idempotency_key,
        r.customer_id,
        r.status,
        CAST(r.amount AS DECIMAL(18, 2)) AS request_amount,
        r.created_at,
        ROW_NUMBER() OVER (
            PARTITION BY r.idempotency_key
            ORDER BY r.created_at ASC, r.request_id ASC
        ) AS rn
    FROM payment_requests AS r
    WHERE r.created_at >= TIMESTAMP '2026-05-01 00:00:00+07'
      AND r.created_at <  TIMESTAMP '2026-05-02 00:00:00+07'
)
SELECT
    request_id,
    idempotency_key,
    customer_id,
    status,
    request_amount,
    created_at,
    rn
FROM ranked_requests
WHERE rn > 1
ORDER BY idempotency_key ASC, rn ASC
LIMIT 500;

-- ----------------------------------------------------------------------------
-- 3. NULL COMPLETENESS & STUCK-STATUS PROFILING
-- Audits mandatory column nulls and stuck PENDING aging within a date slice.
-- ----------------------------------------------------------------------------
SELECT
    t.status,
    COUNT(t.txn_id) AS row_count,
    SUM(CASE WHEN t.customer_id IS NULL THEN 1 ELSE 0 END) AS null_customer_count,
    SUM(CASE WHEN t.external_ref IS NULL OR TRIM(t.external_ref) = '' THEN 1 ELSE 0 END) AS blank_ref_count,
    SUM(
        CASE
            WHEN t.status = 'PENDING'
             AND t.created_at < CURRENT_TIMESTAMP - INTERVAL '15 minutes'
            THEN 1
            ELSE 0
        END
    ) AS stuck_over_15m_count,
    SUM(CAST(COALESCE(t.amount, 0) AS DECIMAL(18, 2))) AS total_amount
FROM transactions AS t
WHERE t.created_at >= TIMESTAMP '2026-05-01 00:00:00+07'
  AND t.created_at <  TIMESTAMP '2026-05-02 00:00:00+07'
GROUP BY t.status
ORDER BY row_count DESC;

-- ----------------------------------------------------------------------------
-- 4. LEDGER VS. TRANSACTION CONTROL-TOTAL RECONCILIATION (COUNT & DECIMAL SUM)
-- Compares business order settlements against accounting GL credit entries.
-- ----------------------------------------------------------------------------
WITH txn_daily AS (
    SELECT
        t.posting_date,
        COUNT(t.txn_id) AS txn_count,
        SUM(CAST(COALESCE(t.amount, 0) AS DECIMAL(18, 2))) AS txn_total_amount
    FROM transactions AS t
    WHERE t.posting_date >= DATE '2026-05-01'
      AND t.posting_date <= DATE '2026-05-07'
      AND t.status = 'SETTLED'
    GROUP BY t.posting_date
),
ledger_daily AS (
    SELECT
        l.posting_date,
        COUNT(l.ledger_entry_id) AS ledger_count,
        SUM(CAST(COALESCE(l.credit_amount, 0) AS DECIMAL(18, 2))) AS ledger_total_amount
    FROM gl_ledger_entries AS l
    WHERE l.posting_date >= DATE '2026-05-01'
      AND l.posting_date <= DATE '2026-05-07'
      AND l.account_code = '210101'
    GROUP BY l.posting_date
)
SELECT
    COALESCE(t.posting_date, l.posting_date) AS posting_date,
    COALESCE(t.txn_count, 0) AS txn_count,
    COALESCE(l.ledger_count, 0) AS ledger_count,
    COALESCE(t.txn_count, 0) - COALESCE(l.ledger_count, 0) AS count_variance,
    COALESCE(t.txn_total_amount, CAST(0 AS DECIMAL(18, 2))) AS txn_total_amount,
    COALESCE(l.ledger_total_amount, CAST(0 AS DECIMAL(18, 2))) AS ledger_total_amount,
    COALESCE(t.txn_total_amount, CAST(0 AS DECIMAL(18, 2)))
        - COALESCE(l.ledger_total_amount, CAST(0 AS DECIMAL(18, 2))) AS amount_variance
FROM txn_daily AS t
FULL OUTER JOIN ledger_daily AS l
    ON t.posting_date = l.posting_date
ORDER BY posting_date ASC;
