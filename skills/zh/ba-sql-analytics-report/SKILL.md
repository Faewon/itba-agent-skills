---
name: ba-sql-analytics-report
description: >-
  编写生产环境安全的 BA 数据诊断与财务对账 SQL 查询（孤儿记录检测、ROW_NUMBER 去重审计、
  空值与卡单剖析、DECIMAL 账本与交易控制总额核对），并撰写可追溯的 BI/运营报表与 KPI 规格
  说明书（RPT-xx、KPI-xx，含精确分子/分母公式、T+0/T+1 日终截止时间、时区、HALF_UP 舍入、
  RBAC 脱敏与导出上限）。适用于"对账 SQL"、"BA 数据排查 SQL"、"报表规格书"、"BI 看板需求"、
  "KPI 公式定义"、"reconciliation SQL"、"report specification"。
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: \"1.1.0\"
  category: data-analytics
  sdlc_phase: phase-5-data-cutover
---

# BA 生产安全 SQL 对账与 BI 报表规格专家

## 定位与适用场景
一方面帮助 ITBA 编写可直接交付运维在只读从库执行的 **零风险数据排查与财务对账 SQL**（严防全表扫描、笛卡尔积爆炸和浮点精度丢失）；另一方面将业务团队模糊的“要看看板/报表”转化为精确到 **分子/分母公式、日终截点（Cut-off）、时区、舍入规则与导出脱敏权限** 的报表规格说明书（`RPT-xx` / `KPI-xx`）。

### 配套资产包（5 组件结构）
- **生产安全 SQL 模板：** [templates/diagnostic-queries-template.sql](./templates/diagnostic-queries-template.sql)
- **BI 报表规格模板：** [templates/report-spec-template.md](./templates/report-spec-template.md)
- **BA SQL 安全与 KPI 口径规范：** [references/ba-sql-and-bi-rules.md](./references/ba-sql-and-bi-rules.md)
- **实战范例（日终财务对账报表）：** [references/worked-example-reconciliation-report.md](./references/worked-example-reconciliation-report.md)
- **KPI 截止与舍入规则配置：** [assets/kpi-cutoff-rounding-config.json](./assets/kpi-cutoff-rounding-config.json)
- **确定性 SQL 与报表校验脚本：** [scripts/validate_sql_and_report.py](./scripts/validate_sql_and_report.py)

### 不适用场景（负向路由）
- **不要用于** 设计新库 3NF 物理表结构 → 请调用 `ba-erd-data-model`。
- **不要用于** 编写老系统全量停机割接与回滚手册 → 请调用 `ba-data-migration-cutover`。

## 执行工作流

1. **编写生产安全诊断/对账 SQL（`.sql`）：**
   - 仅限只读 `SELECT / WITH`（严禁 `DROP/TRUNCATE/DELETE/UPDATE`）；严禁无 `LIMIT` 的 `SELECT *`；所有 `JOIN` 必须显式指定 `ON / USING`；金额汇总强制 `CAST(... AS DECIMAL(18,2))`（严禁 `FLOAT/REAL/DOUBLE`）；先在 CTE 内分别聚合再关联防 `1:N` 放大。

2. **编写 BI / 运营报表规格（`RPT-xx` & `KPI-xx`）：**
   - 基于 [templates/report-spec-template.md](./templates/report-spec-template.md) 与 [references/ba-sql-and-bi-rules.md](./references/ba-sql-and-bi-rules.md) 明确每项指标的 **精确公式（分子/分母与 `NULLIF` 防除零）**、**日终截止窗口（T+0 / T+1 / 23:59:59）**、**时区（如 `Asia/Shanghai` / `UTC+8`）**、舍入方式、权限脱敏与导出行数上限。参考 [references/worked-example-reconciliation-report.md](./references/worked-example-reconciliation-report.md)。

3. **确定性脚本校验闭环：**
   ```bash
   python3 ./scripts/validate_sql_and_report.py <path/to/queries.sql> <path/to/report-spec.md>
   ```
   确保 SQL 安全规则与报表公式/截点/时区检查全部通过，退出码为 `0`。

## Anti-Patterns 与业务红线
- **严禁在生产库或从库跑无 `LIMIT` 的 `SELECT *` 或无日期过滤的全表扫描。**
- **严禁对金额列使用 `FLOAT/DOUBLE` 强制类型转换或跳过 `NULLIF` 导致除零崩溃。**
- **严禁报表规格缺少日终截点（Cut-off）与时区定义：** 不写清时区与截点必然导致财务与业务数据打架。

## 预期交付物
1. 经 [scripts/validate_sql_and_report.py](./scripts/validate_sql_and_report.py) 验证通过的诊断/对账 `.sql` 脚本与 BI 报表规格 `.md`。
2. **下游衔接建议：** 在迁移项目中衔接 `ba-data-migration-cutover` 作为 ETL 后置对账门禁。
