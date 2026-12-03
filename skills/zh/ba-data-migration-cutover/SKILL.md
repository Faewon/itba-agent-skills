---
name: ba-data-migration-cutover
description: >-
  编写端到端数据迁移与上线割接方案（Data Migration & Cutover Specification），涵盖
  迁移范围界定（活跃数据 vs. 历史归档）、源到目标数据映射规范（DMS / MAP-xx）、数据清洗与
  脏数据隔离区规则（CLN-xx）、ETL 前后行数与财务总账零差额对账门禁（0.00 差额），以及精确到
  分钟的割接与回滚演练手册（数据冻结窗口、Go/No-Go 放行决策、不可回退点 PoNR 与 RBK-xx 回滚步骤）。
  适用于"数据迁移方案"、"源目标映射"、"上线割接计划"、"ETL 对账"、"上线回滚方案"、
  "data migration spec"、"cutover plan"。
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: \"1.1.0\"
  category: data-migration
  sdlc_phase: phase-5-data-cutover
---

# 数据迁移（DMS）与上线割接回滚方案专家

## 定位与适用场景
在老旧核心替换、ERP 升级或账务系统迁移项目中，主导编制经得起零差额审计与停机演练的 **数据迁移与割接作战手册**，打通“范围界定 → 字段级映射（`MAP-xx`）→ 脏数据清洗隔离（`CLN-xx`）→ 笔数与金额双零差额对账（`REC-xx`）→ 数据冻结/放行/不可回退点/限时回滚（`CUT-xx` / `RBK-xx`）”全链路。

### 配套资产包（5 组件结构）
- **迁移与割接模板：** [templates/migration-cutover-template.md](./templates/migration-cutover-template.md)
- **对账与割接法则手册：** [references/migration-reconciliation-cutover.md](./references/migration-reconciliation-cutover.md)
- **实战范例（账户核心迁移）：** [references/worked-example-account-migration.md](./references/worked-example-account-migration.md)
- **对账门禁静态配置：** [assets/reconciliation-gates-config.json](./assets/reconciliation-gates-config.json)
- **确定性校验脚本：** [scripts/validate_migration_plan.py](./scripts/validate_migration_plan.py)

### 不适用场景（负向路由）
- **不要用于** 日常 BI 报表与业务 KPI 口径设计 → 请调用 `ba-sql-analytics-report`。
- **不要用于** 实时 REST API 字段映射 → 请调用 `ba-api-integration-spec`。

## 执行工作流

1. **界定迁移范围与策略：**
   - 区分迁入新核心的热数据（如近 2 年活跃账户与未结余额）与转入冷归档库的只读历史数据，选定 Big-Bang 停机割接或分批灰度策略。

2. **编制源到目标数据映射规范（DMS / `MAP-xx`）与清洗隔离规则（`CLN-xx`）：**
   - 写清源表字段、目标表字段、类型转换、空值默认策略以及无法自动修复脏数据的 **隔离区（Quarantine Table）** 处理机制。

3. **定义 ETL 前后双零差额对账门禁（`REC-xx`）：**
   - 必须同时核验 **记录行数完整性（`COUNT`）** 与 **财务控制总额零差额（`SUM` 差额 `= 0.00`）**。

4. **编写分钟级割接与限时回滚手册（`CUT-xx` & `RBK-xx`）：**
   - 明确 **数据冻结窗口（Data Freeze / READ ONLY）**、**Go/No-Go 放行决策会**、**不可回退点（Point of No Return / PoNR）** 以及在 PoNR 之前触发的 **回滚步骤（`RBK-xx`）**。参考 [references/migration-reconciliation-cutover.md](./references/migration-reconciliation-cutover.md) 与 [references/worked-example-account-migration.md](./references/worked-example-account-migration.md)。

5. **确定性脚本校验闭环：**
   ```bash
   python3 ./scripts/validate_migration_plan.py <path/to/migration-plan.md>
   ```
   确认 7 大必备板块齐全且同时覆盖行数 + 金额对账与回滚预案，退出码为 `0`。

## Anti-Patterns 与业务红线
- **严禁只核对行数不核对财务总余额：** 行数一致但金额字段因精度截断出现分厘差额属于 P0 级财务事故。
- **严禁上线计划缺少数据冻结（Data Freeze）或回滚方案（Rollback）：** 没有限时回滚步骤的割接严禁放行。
- **严禁将脏数据静默丢弃：** 所有校验失败的源记录必须进入隔离表（Quarantine）生成明细报告由业务签字确认。

## 预期交付物
1. 经 [scripts/validate_migration_plan.py](./scripts/validate_migration_plan.py) 验证通过的完整数据迁移与上线割接方案。
2. **下游衔接建议：** 进入 `ba-uat-test-suite` 组织全真彩排（Dress Rehearsal）与迁移验收签字。
