-- ============================================================================
-- ITBA 生产安全数据诊断与财务对账 SQL 模板包
-- 安全红线：
--   1. 仅限只读 SELECT / WITH 查询（在只读从库或预发库执行）。
--   2. 显式列投影 + 索引时间窗口过滤 + 明细导出必带 LIMIT。
--   3. 所有金额汇总采用定点 DECIMAL(18,2)（严禁 FLOAT/REAL/DOUBLE）。
--   4. 跨表对账前先在 CTE 中分别预聚合，防止 1:N 关联翻倍。
-- ============================================================================

-- 1. 孤儿记录检测（查找缺失有效父账户的交易明细）
SELECT
    c.txn_id,
    c.account_id,
    c.status,
    CAST(c.amount AS DECIMAL(18, 2)) AS txn_amount,
    c.created_at
FROM transactions AS c
LEFT JOIN accounts AS p
    ON c.account_id = p.account_id
WHERE c.created_at >= TIMESTAMP '2026-05-01 00:00:00+08'
  AND c.created_at <  TIMESTAMP '2026-05-02 00:00:00+08'
  AND p.account_id IS NULL
ORDER BY c.created_at DESC
LIMIT 500;

-- 2. 幂等键/业务主键重复检测（ROW_NUMBER 隔离 rn > 1 重复记录）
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
    WHERE r.created_at >= TIMESTAMP '2026-05-01 00:00:00+08'
      AND r.created_at <  TIMESTAMP '2026-05-02 00:00:00+08'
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

-- 3. 总账与交易流水日终控制总额对账（笔数与 DECIMAL 金额双核）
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
