# 参考规范：BA 生产安全 SQL 与 BI 报表口径法则

1. **SQL 四大安全铁律：** 只读查询（严禁 DML/DDL）、明示字段投影与 `LIMIT`、严禁无 `ON/USING` 的隐式笛卡尔积、财务金额一律 `DECIMAL(18,2)` 定点聚合。
2. **防 `1:N` 关联翻倍：** 跨表对账时务必先在各自 CTE 中按统计粒度（如 `posting_date`）`GROUP BY` 聚合后再 `FULL OUTER JOIN`。
3. **KPI 口径四要素：** 精确分子/分母与 `NULLIF(..., 0)` 防除零、明确日终截点（如 `T+1 23:59:59`）、显式时区（`Asia/Shanghai` / `UTC+8`）、舍入规则（`HALF_UP` 保留 2 位小数）。
