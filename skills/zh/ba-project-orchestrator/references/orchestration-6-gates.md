# 6 关卡 ITBA 交付轨道与准出标准

## 1. 选择合适的交付轨道

| 轨道（Track） | 适用场景 | 强制执行技能序列 |
| :--- | :--- | :--- |
| **Track A — 新产品/新功能建设（Greenfield）** | 从零打造数字银行 App、SaaS 模块或预约平台 | `ba-stakeholder-scope` → `ba-elicitation-plan` → `ba-brd-writer` → `ba-bpmn-architect` → `ba-srs-writer` → `ba-usecase-spec` → `ba-uml-state-activity` → `ba-screen-ui-spec` → `ba-wireframe-prototype` → `ba-rbac-audit-spec` → `ba-erd-data-model` → `ba-api-integration-spec` → `ba-spec-reviewer` → `ba-uat-test-suite` |
| **Track B — 存量核心迁移与割接（Migration）** | 替换老旧核心数据库、ERP 或账务系统并要求零差额对账 | `ba-stakeholder-scope` → `ba-gap-ooa` → `ba-erd-data-model` → `ba-data-migration-cutover` → `ba-sql-analytics-report` → `ba-uat-test-suite` → `ba-spec-reviewer` |
| **Track C — 基线签收后变更请求（Post-Baseline CR）** | 在 `v1.0` 基线签收后变更已锁定需求 | `ba-change-request-impact` → 更新受影响基线规格（`ba-brd-writer` / `ba-srs-writer` / `ba-erd-data-model` / `ba-api-integration-spec` / `ba-uat-test-suite`）→ `ba-spec-reviewer` |

---

## 2. 刚性关卡准出标准（Hard Gate Exit Criteria）

- **Gate 1 准出：** 10 列干系人登记册校验通过（策略负责人仅限交付团队角色）；范围内/范围外明确拆分客户端与运营后台。
- **Gate 2 准出：** `BRD` 具备完整 `OBJ/BR/FR/NFR`、`Must <= 70%`、NFR 全量量化、已记录安全驳回项，且 `.drawio` BPMN 通过 XML 校验。
- **Gate 3 准出：** `SRS` 完成 `FR -> SYS` 映射并定义 `CRON-xx`；状态图通过 `validate_state_puml.py`；`UC-xx` / `US-xx` 100% 覆盖 `Must` 类 `FR-xx`。
- **Gate 4 准出：** `SCR-xx` 覆盖 5 种 UI 状态（含可选可交互 HTML 线框图）；RBAC 权限矩阵 0 处经办-复核（SoD）冲突；ERD 通过 `validate_erd_puml.py`；API 时序图通过 `validate_sequence_puml.py`。
- **Gate 5 准出：** SQL 对账脚本通过安全检查；迁移方案强制要求 `0.00` 财务总账差额及限时回滚步骤。
- **Gate 6 准出：** `ba-spec-reviewer` 输出 `PASS`（`0` 严重缺陷）；UAT 覆盖 100% `FR-xx -> TC-xx`；全文 `0` 处未关闭的 `[待确认]` 标记。
