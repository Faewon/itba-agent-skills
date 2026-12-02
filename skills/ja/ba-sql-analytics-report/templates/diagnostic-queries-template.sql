-- ============================================================================
-- ITBA 本番安全データ診断・会計突合 SQL テンプレート集
-- ガードレール：
--   1. 読み取り専用 SELECT / WITH のみ（リードレプリカ／検証環境で実行）
--   2. 明示カラム指定＋日付レンジ条件＋明細取得は LIMIT 必須
--   3. 金額集計はすべて DECIMAL(18,2) 固定小数点（FLOAT/REAL/DOUBLE 厳禁）
--   4. 1:N 結合による二重計上を防ぐため CTE で事前集約
-- ============================================================================

-- 1. 孤立レコード検出（親口座が存在しない取引明細の抽出）
SELECT
    c.txn_id,
    c.account_id,
    c.status,
    CAST(c.amount AS DECIMAL(18, 2)) AS txn_amount,
    c.created_at
FROM transactions AS c
LEFT JOIN accounts AS p
    ON c.account_id = p.account_id
WHERE c.created_at >= TIMESTAMP '2026-05-01 00:00:00+09'
  AND c.created_at <  TIMESTAMP '2026-05-02 00:00:00+09'
  AND p.account_id IS NULL
ORDER BY c.created_at DESC
LIMIT 500;

-- 2. 冪等キー重複検出（ROW_NUMBER による rn > 1 抽出）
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
    WHERE r.created_at >= TIMESTAMP '2026-05-01 00:00:00+09'
      AND r.created_at <  TIMESTAMP '2026-05-02 00:00:00+09'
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

-- 3. 総勘定元帳 vs. 取引明細コントロール合計突合（件数＆DECIMAL 合計金額）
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
