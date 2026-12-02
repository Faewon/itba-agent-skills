# ITBA 方法论、5 组件技能标准与 6 大质量关卡

本规范统一约束 `itba-agent-skills` 中的全部 **31 项 BABOK® v3 与现代企业多语言技能（EN / VI / ZH / JA 共 124 个独立 5 组件技能包）**，确保从战略规划、前期调研、业务分析、流程与数据建模、系统技术设计、数据迁移对账、UAT 验收、变更治理到上线后评估的全链路均具备 **双向需求可追溯性（RTM）** 与确定性脚本校验能力。

---

## 1. 独立 5 组件技能包标准（5-Component Skill Standard）

`skills/{en,vi,zh,ja}/<skill-name>/` 下的每个技能目录均完整封装以下 5 大组件，支持在仓库内或安装至 `~/.claude/skills/`、`~/.cursor/skills/`、`~/.gemini/config/skills/` 后零外链独立运行：

1. **`SKILL.md`（`<= 500` 行）：** `agentskills.io` 标准 YAML 元数据（`name`、`description`、`license`、`compatibility`、`metadata`）+ 负向路由 + 输入调研关卡 + 指令式工作流 + Anti-Patterns 红线。
2. **`scripts/`：** 零第三方依赖的 Python 3 确定性校验脚本（支持 `--help`，返回标准 `0`/`1` 退出码）。
3. **`references/`（单层目录）：** 行业规范、审计细则、建模规则与实战范例，按需加载。
4. **`assets/`：** 静态 JSON Schema、正则/样式预设与领域配置表。
5. **`templates/`：** 规范化输出模板（`.md`、`.drawio`、`.puml`、`.yaml`、`.sql`、`.html`）。

---

## 2. 端到端标准编号规范（End-to-End RTM）

| 前缀 | 交付物 / 要素 | 示例 | 主责技能 |
| :---: | :--- | :---: | :--- |
| `Q-xx` | 角色化开放调研问题 | `Q-01` | `ba-elicitation-plan` |
| `DEC-xx` | 会议已确认决策 | `DEC-01` | `ba-meeting-minutes` |
| `OQ-xx` | 待确认开放问题 | `OQ-01` | 全部技能 |
| `GAP-xx` | 现状到目标差距项 | `GAP-01` | `ba-gap-ooa` |
| `OBJ-xx` | 商业目标 | `OBJ-01` | `ba-brd-writer` |
| `BR-xx` | 业务与合规规则 | `BR-01` | `ba-brd-writer` |
| `FR-xx` | 功能需求（MoSCoW） | `FR-01` | `ba-brd-writer` |
| `NFR-xx` | 可量化非功能需求 | `NFR-01` | `ba-brd-writer` |
| `SYS-xx` | 系统功能模块规格 | `SYS-01` | `ba-srs-writer` |
| `CRON-xx` | 定时批处理任务 | `CRON-01` | `ba-srs-writer` |
| `UC-xx` | 13 要素用例规格 | `UC-01` | `ba-usecase-spec` |
| `US-xx` | 敏捷用户故事（INVEST） | `US-01` | `ba-user-story` |
| `SCR-xx` | 页面 UI 规格 | `SCR-01` | `ba-screen-ui-spec` |
| `EVT-xx` | 多渠道事件通知 | `EVT-01` | `ba-rbac-audit-spec` |
| `API-xx` | REST/Webhook 接口契约 | `API-01` | `ba-api-integration-spec` |
| `RPT-xx` / `KPI-xx` | 报表与 KPI 公式口径 | `RPT-01` | `ba-sql-analytics-report` |
| `TC-xx` | UAT 验收测试用例 | `TC-01` | `ba-uat-test-suite` |
| `CR-xx` | 基线后变更请求 | `CR-01` | `ba-change-request-impact` |
| `REV-xx` | 需求规格审计规则 | `REV-01` | `ba-spec-reviewer` |

---

## 3. 全生命周期 6 大质量关卡（Quality Gates）

1. **Gate 1（调研与范围）：** 10 列干系人登记册策略负责人仅限交付团队（PM/BA/Tech Lead）；未决问题隔离于 `OQ-xx`，严禁混入 `DEC-xx`。
2. **Gate 2（业务分析与 BPMN）：** `FR-xx` 拆分客户端与运营后台且 `Must <= 70%`；`NFR-xx` 全量量化；OOA 严分外部参与者与持久对象；`.drawio` BPMN 通过 XML 校验。
3. **Gate 3（功能与行为规格）：** SRS 完成 `FR -> SYS` 映射并规范 `CRON-xx` 锁与重试；状态机无死胡同/不可达状态；`UC-xx` 严分触发条件与前置条件。
4. **Gate 4（系统技术设计）：** `SCR-xx` 完整定义 5 种 UI 状态与字段校验；RBAC 落实四眼职责分离（`Maker != Checker`）；ERD 满足 3NF 且金额强制 `DECIMAL(19,4)`；API 时序图包含 `Idempotency-Key` 与超时降级。
5. **Gate 5（数据、迁移与 BI）：** 诊断/对账 SQL 禁用无上限 `SELECT *` 与浮点汇总，报表写明 `T+0/T+1` 截点与时区；数据迁移强制 `0.00` 财务差额与限时回滚。
6. **Gate 6（审计、UAT 与变更）：** `audit_spec_traceability.py --require-tc` 验证 `100% FR -> UC/US -> TC` 覆盖且全文 `0` 未关闭 `[待确认]`；签收后变更强制走 `CR-xx` 六层影响评估。

---

## 4. 防幻觉红线（Anti-Hallucination Rule）
- 凡缺少事实输入（姓名、截止日期、合规阈值、SLA、费率公式），必须显式标注 **`[待确认]`**，严禁自行杜撰数字或政策。

---

## 5. BABOK® Guide v3 100% 全面对齐
- **BACCM™ 六大核心概念：** Change、Need、Solution、Stakeholder、Value、Context。
- **四层需求分类体系：** 商业需求（`OBJ-xx`）、干系人需求（`STK-xx`）、解决方案需求（`FR-xx` / `NFR-xx`）与过渡需求（`TRN-xx`）。
- **7.2 核实（Verification）vs. 7.3 确认（Validation）：** 核实检查 9 项需求质量特性；确认核验商业价值对齐。
- **30 项任务 / 29 项能力 / 50 项技术 / 5 大视角完整映射：** 详见 [BABOK-V3-COVERAGE-MATRIX.md](../en/BABOK-V3-COVERAGE-MATRIX.md)。
