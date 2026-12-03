---
name: ba-project-orchestrator
description: >-
  从原始业务构想出发，端到端编排全生命周期 ITBA 项目工作流，横跨 6 大 SDLC 质量关卡，
  选择最佳交付轨道（新产品建设 Track A、核心系统迁移 Track B 或基线后变更请求 Track C），
  按序协同调用各专业 BA 技能，并维护经 scripts/validate_master_tracker.py 校验的
  ba-spec/MASTER.md 总控追踪表。适用于"运行全流程 BA 工作流"、"编排 BA 项目"、
  "启动 BA 自动导航"、"端到端规划 BA 交付物"或"跟踪 ba-spec MASTER.md"等请求。
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: \"1.1.0\"
  category: orchestration
  sdlc_phase: end-to-end-lifecycle
---

# BA 项目总控编排器（端到端 6 关卡自动导航）

## 定位与适用场景
当用户提出原始业务构想或项目简报，希望按标准流程依次产出完整 BA 交付物而无需手工判断下一步应调用哪个专业技能时，本技能担任 **首席 ITBA 协调官（Lead ITBA Coordinator）**。它负责初始化并持续维护单一可信进度台账（`ba-spec/MASTER.md`），强制执行 **6 大阶段质量关卡（Quality Gates）**，防止跳过上游调研直接进入技术设计，并通过 [scripts/validate_master_tracker.py](./scripts/validate_master_tracker.py) 确定性校验关卡就绪度。

### 不适用场景（负向路由）
- **用户仅需要单一独立交付物**（例如：“只需画 ERD”→ `ba-erd-data-model`、“只需写 BRD”→ `ba-brd-writer`、“只需编写 UAT 测试用例”→ `ba-uat-test-suite`）——请直接调用对应专业技能！

## 输入调研关卡
初始化 `ba-spec/MASTER.md` 前，须确认以下信息：
1. **项目轨道类型（Track）：** `Track A（新产品/新功能建设）`、`Track B（存量核心迁移与割接）` 或 `Track C（基线签收后变更请求 CR）`。
2. **目标行业与合规约束：** 银行/金融科技、SaaS、医疗、电商及相关监管时间节点。
3. **已有文档资产：** 是否已有会议纪要、干系人清单或已签收 BRD，以便将已完成关卡标记为 `DONE`。

若上线日期或干系人负责人尚未明确，仍须基于 [templates/master-tracker-template.md](./templates/master-tracker-template.md) 生成台账，并将未决信息标记为 `[待确认]`。

## 执行工作流

1. **选定轨道并初始化 `ba-spec/MASTER.md`：**
   - 读取 [assets/orchestration-gates-config.json](./assets/orchestration-gates-config.json) 与 [references/orchestration-6-gates.md](./references/orchestration-6-gates.md) 中的 6 关卡标准路由表。
   - 依据 [templates/master-tracker-template.md](./templates/master-tracker-template.md) 生成 `ba-spec/MASTER.md`，写明交付物路径、负责技能 ID 与关卡准出标准。

2. **跨越 6 大质量关卡按序编排专业技能：**
   - **关卡 1（Gate 1）— 调研与范围界定：** `ba-stakeholder-scope` → `ba-elicitation-plan` → `ba-meeting-minutes`
   - **关卡 2（Gate 2）— 业务分析与流程建模：** `ba-gap-ooa` → `ba-bpmn-architect` → `ba-brd-writer`
   - **关卡 3（Gate 3）— 功能与行为规格说明：** `ba-srs-writer` → `ba-usecase-spec` → `ba-uml-state-activity` → `ba-user-story`
   - **关卡 4（Gate 4）— 系统与界面技术设计：** `ba-screen-ui-spec` → `ba-wireframe-prototype` → `ba-rbac-audit-spec` → `ba-erd-data-model` → `ba-api-integration-spec`
   - **关卡 5（Gate 5）— 数据、SQL 与上线割接：** `ba-sql-analytics-report` → `ba-data-migration-cutover`
   - **关卡 6（Gate 6）— 质量审计、UAT 与变更治理：** `ba-spec-reviewer` → `ba-uat-test-suite` → `ba-change-request-impact`
   - *原理：* 逐关透传上游标识（`OBJ -> BR -> FR -> SYS -> UC/US -> SCR/API -> TC`），确保 `100%` 双向 RTM 需求可追溯且零孤儿需求。
   - 完整实战范例参见 [references/worked-example-master-tracker.md](./references/worked-example-master-tracker.md)。

3. **执行关卡准出校验与办公文档导出：**
   - 若上游产物仍为 `BLOCKED` 或未通过自带校验脚本，严禁越级推进。
   - 通过 Gate 6 后，可选调用 `scripts/export_office.py` 导出可供管理层审阅的 `.docx` 与 `.xlsx` 文档包。

4. **确定性脚本校验：**
   - 使用 [scripts/validate_master_tracker.py](./scripts/validate_master_tracker.py) 校验 `ba-spec/MASTER.md`：
     ```bash
     python3 ./scripts/validate_master_tracker.py <path-to-MASTER.md>
     ```

- **静态配置与规则 Schema（`assets/`）：** [orchestration-gates-config.json](./assets/orchestration-gates-config.json) — 覆盖新建、迁移、变更三条轨道的 6 关卡路由矩阵。

## Anti-Patterns 与业务红线
- **严禁跳过上游关卡直接画图写表：** 未明确 `OBJ/BR/FR` 范围与规则前，不得直接启动 ERD 或 API 设计。
- **严禁带病放行：** 只要 Gate 1–4 存在 `PENDING`/`BLOCKED` 项，或仍有未关闭的 `[待确认]` 占位符，绝对不可将总体状态置为 `READY_FOR_DEV` 或 `SIGN_OFF`。
- **严禁混用轨道：** 存量核心迁移项目不可省略 `ba-data-migration-cutover` 与 `ba-sql-analytics-report` 对账关卡。
- **严禁捏造项目里程碑或负责人：** 未经干系人确认的日期与归属一律标记 `[待确认]`。

## 预期交付物
1. 经 [scripts/validate_master_tracker.py](./scripts/validate_master_tracker.py) 验证通过的 `ba-spec/MASTER.md`。
2. 清晰的当前关卡状态、未决 `[待确认]` 列表与下一个推荐调用的专业技能指令。
