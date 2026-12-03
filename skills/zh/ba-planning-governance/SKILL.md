---
name: ba-planning-governance
description: >-
  依据 BABOK v3 编写业务分析规划、治理、信息管理与需求架构计划，涵盖预测型/适应型/混合型
  BA 方法（3.1）、决策审批与变更控制治理（3.3）、需求追溯/属性/复用信息管理（3.4）、
  BA 绩效指标与经验教训（3.5）以及需求架构视图（7.4），经 scripts/validate_ba_plan.py 校验。
  适用于"BA 规划方法"、"BA 治理计划"、"需求信息管理"、"需求架构"、"需求复用"、"BA 绩效指标"。
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: \"1.1.0\"
  category: planning-governance
  sdlc_phase: phase-0-planning
---

# BABOK v3 业务分析规划、治理与需求架构专家（第 3 章 & 7.4）

## 定位与适用场景
在启动需求调研前落地 **BABOK® Guide v3 第 3 章（业务分析规划与监控）** 与 **任务 7.4（定义需求架构）**：明确采用 **预测型（Predictive）/ 适应型（Adaptive）/ 混合型（Hybrid）** BA 方法，固化决策与审批治理、需求属性/追溯/复用机制及 BA 绩效 KPI。

### 配套资产包（5 组件结构）
- **规划与治理模板：** [templates/ba-planning-governance-template.md](./templates/ba-planning-governance-template.md)
- **BABOK 规划治理指南：** [references/babok-bapm-governance-guide.md](./references/babok-bapm-governance-guide.md)
- **实战范例（eKYC BA 规划）：** [references/worked-example-ekyc-ba-plan.md](./references/worked-example-ekyc-ba-plan.md)
- **治理静态配置：** [assets/ba-governance-config.json](./assets/ba-governance-config.json)
- **确定性校验脚本：** [scripts/validate_ba_plan.py](./scripts/validate_ba_plan.py)

### 不适用场景（负向路由）
- **不要用于** 编制 10 列干系人登记册 → 请调用 `ba-stakeholder-scope`。
- **不要用于** BACCM、SWOT 或过渡需求战略分析 → 请调用 `ba-strategy-analysis`。

## 执行工作流
1. **选定 BA 方法（3.1）：** 明确预测型、适应型或混合型方法及交付物正式程度。
2. **建立 BA 治理机制（3.3）：** 明确决策权限、变更控制流程（CCB）、优先级规则与签收审批流。
3. **规范信息管理与需求架构（3.4, 5.2, 7.4）：** 明确 4 类追溯关系（`Derive/Depends/Satisfy/Validate`）、需求属性、复用资产库与多视角视图（Viewpoints）。
4. **制定 BA 绩效指标与复盘机制（3.5）：** 参照 [references/babok-bapm-governance-guide.md](./references/babok-bapm-governance-guide.md) 与 [references/worked-example-ekyc-ba-plan.md](./references/worked-example-ekyc-ba-plan.md)。
5. **确定性脚本校验：**
   ```bash
   python3 ./scripts/validate_ba_plan.py <path/to/ba-plan.md>
   ```

## Anti-Patterns 与业务红线
- **严禁未定预测型 vs. 适应型方法就盲目调研。**
- **严禁审批权限模糊或缺失需求属性与复用机制。**
- **严禁杜撰日期或工具名称：** 未决内容一律标记 `[待确认]`。

## 预期交付物
1. 经 [scripts/validate_ba_plan.py](./scripts/validate_ba_plan.py) 验证通过的 BA 规划、治理与需求架构方案。
2. **下游衔接建议：** 进入 `ba-strategy-analysis` 与 `ba-stakeholder-scope`。
