---
name: ba-uml-state-activity
description: >-
  使用 PlantUML 生成 UML 状态机图（State Diagram）与泳道活动图（Activity Diagram），
  完整覆盖单一业务对象的全生命周期状态（Pending、UnderReview、Approved、Rejected、
  Expired、Cancelled）及活动图十大标准构件，并由确定性图论校验脚本拦截死胡同状态与不可达状态。
  适用于"状态图"、"状态机"、"生命周期流转"、"活动图"、"PlantUML 状态图"、
  "state diagram"、"state machine"、"activity diagram"。
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: \"1.1.0\"
  category: behavioral-modeling
  sdlc_phase: phase-3-functional-spec
---

# UML 状态机图与泳道活动图专家（PlantUML）

## 定位与适用场景
用于在功能规格阶段精准建模核心业务实体（如订单、开户申请、退款单、工单）的 **完整状态生命周期**（State Machine），以及复杂算法/审批逻辑的 **泳道活动图**（Activity Diagram），确保系统不会出现非法状态跃迁或“卡死”的孤立状态。

### 配套资产包（5 组件结构）
- **状态图模板：** [templates/state-template.puml](./templates/state-template.puml)
- **活动图模板：** [templates/activity-template.puml](./templates/activity-template.puml)
- **PlantUML 建模规范：** [references/plantuml-state-activity.md](./references/plantuml-state-activity.md)
- **PlantUML 主题配置：** [assets/plantuml-theme.cfg](./assets/plantuml-theme.cfg)
- **确定性状态图校验脚本：** [scripts/validate_state_puml.py](./scripts/validate_state_puml.py)

### 不适用场景（负向路由）
- **不要用于** 跨部门 BPMN 2.0 `.drawio` 泳道图 → 请调用 `ba-bpmn-architect`。
- **不要用于** 微服务与外部 API 报文时序图 → 请调用 `ba-api-integration-spec`。

## 执行工作流

1. **界定单一状态机对象与全量状态枚举：**
   - 每张状态图仅描述 **一个核心业务对象** 的生命周期（例如 `eKYCApplication`），完整覆盖初始态、中间态、人工复核态、补件态、终态（`Approved` / `Rejected` / `Expired` / `Cancelled`）。

2. **标注迁移事件、守卫条件与动作：**
   - 每条迁移边遵循 `事件 [守卫条件] / 触发动作` 格式，确保从初始伪状态 `[*]` 出发可达所有节点，且所有非终态均存在合规路径通向最终伪状态 `[*]`。参考 [references/plantuml-state-activity.md](./references/plantuml-state-activity.md)。

3. **绘制泳道活动图（可选按需）：**
   - 基于 [templates/activity-template.puml](./templates/activity-template.puml) 清晰描绘泳道分区、并发分叉（`fork / fork again / end fork`）与决策汇聚。

4. **确定性图论校验闭环：**
   ```bash
   python3 ./scripts/validate_state_puml.py <path/to/state.puml>
   ```
   自动检测是否存在不可达状态、无出口死胡同状态或缺失 `[*]` 起止节点，直到退出码为 `0`。

## Anti-Patterns 与业务红线
- **严禁遗留死胡同状态（Dead-End States）：** 任何中间状态若既无超时过期出口、也无取消/终结迁移，必然导致线上僵尸单据。
- **严禁把多个业务实体的状态硬塞进同一张状态图：** 订单状态与支付单状态应各自独立建模。
- **严禁迁移连线不写触发事件与守卫条件：** 空白箭头会让开发自行脑补状态切换逻辑。

## 预期交付物
1. 经 [scripts/validate_state_puml.py](./scripts/validate_state_puml.py) 验证通过的 `.puml` 状态机图（及按需输出的泳道活动图）。
2. **下游衔接建议：** 进入 `ba-erd-data-model` 固化状态枚举字典，或进入 `ba-api-integration-spec` 对齐状态流转接口。
