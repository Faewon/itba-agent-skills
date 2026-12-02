# 数据迁移与上线割接方案（DMS & Cutover Runbook）

- **项目名称：** `<项目名称>`
- **割接窗口：** `<YYYY-MM-DD 00:00 – 04:00 UTC+8>`

---

## 1. 数据迁移范围与策略（Migration Scope）
- **迁移入新库（活跃数据）：** 所有状态为 `ACTIVE` / `FROZEN` 的客户主档、有效账户及近 24 个月流水明细。
- **冷归档（历史数据）：** 超过 24 个月的已结清历史流水转入只读归档库供审计查询。
- **割接模式：** 周末停机窗口 Big-Bang 一次割接（含两轮全量彩排验证）。

---

## 2. 源到目标数据映射规范（Source-to-Target Data Mapping / DMS）

| 映射 ID | 源表.源字段 | 目标表.目标字段 | 转换逻辑与默认值 |
| :-: | :--- | :--- | :--- |
| `MAP-01` | `legacy_cust.id_no` | `customer.id_no_enc` / `id_no_hash` | 去除首尾空格，转大写后执行 `AES-256` 加密与 `SHA-256` 哈希 |
| `MAP-02` | `legacy_acct.bal_amt` | `account.available_balance` | 强制转换为 `DECIMAL(19,4)`，空值阻断入隔离区 |

---

## 3. 数据清洗与脏数据隔离区规则（Data Cleansing & Quarantine）
- **`CLN-01` 重复证件号合并：** 依据主账户保留规则合并重复记录，留存映射审计表。
- **`CLN-02` 脏数据隔离（Quarantine）：** 余额为空或负值异常的记录写入 `migration_quarantine` 隔离表，上线前 7 天交由业务清理完结。

---

## 4. ETL 前后对账门禁（Reconciliation Checkpoints）
- **`REC-01` 行数完整性核验（Row Count）：** 核对 `COUNT(*)` 满足 `源有效记录数 == 目标入库记录数 + 隔离区记录数`（容差 `0`）。
- **`REC-02` 财务控制总额核验（Financial Sum）：** 核对 `SUM(CAST(balance AS DECIMAL(19,4)))` 满足 `源总余额 - 目标总余额 == 0.00`（零差额容忍）。

---

## 5. 上线割接与回滚手册（Cutover & Rollback Runbook）

| 步骤 ID | 时间窗口 | 关键里程碑 / 操作 | 负责人 |
| :-: | :---: | :--- | :---: |
| `CUT-01` | `T+00:00` | **数据冻结（Data Freeze）：** 暂停外部渠道入口，老库切为 `READ ONLY` | 运维/DBA |
| `CUT-02` | `T+00:15` | 执行全量增量 ETL 抽取、清洗与加载 | 数据工程 |
| `CUT-03` | `T+02:00` | 运行 `REC-01` 行数与 `REC-02` 总额对账脚本并由业务/财务双签 | BA & 财务 |
| `CUT-04` | `T+02:30` | **Go/No-Go 放行决策会**（`T+03:00` 为 **不可回退点 PoNR**） | 指挥长/PM |

### 回滚触发条件与回滚步骤（Rollback Plan）
- **触发条件：** 在不可回退点（PoNR）前若 `REC-01` 或 `REC-02` 出现非 `0.00` 差额或核心冒烟失败，立即执行回滚：
  - **`RBK-01`：** 保持新系统入口关闭，拒绝新流量切入。
  - **`RBK-02`：** 解除老核心 `READ ONLY` 冻结锁并恢复老系统网关路由。
  - **`RBK-03`：** 验证老系统读写健康检查并发布回滚公告。
