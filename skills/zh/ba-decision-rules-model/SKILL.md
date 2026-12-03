---
name: ba-decision-rules-model
description: >-
  使用 BABOK v3 业务规则分析（10.9：定义型规则 vs. 行为型规则）、DMN 决策建模
  （10.17：带命中策略 Unique/First/Priority/Collect 的决策表）、概念模型（10.11）
  与数据流图 DFD（10.13：上下文与 0 层 DFD）精准建模复杂可重复业务决策，经
  scripts/validate_decision_rules.py 校验。适用于"DMN 决策表"、"决策建模"、"业务规则分析"、
  "定义型与行为型规则"、"命中策略 Hit Policy"、"概念模型"、"数据流图 DFD"。
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: \"1.1.0\"
  category: business-analysis
  sdlc_phase: phase-3-functional-spec
---

# BABOK v3 决策建模（DMN）、业务规则、概念模型与 DFD 专家

## 定位与适用场景
运用 **BABOK® Guide v3 第 10 章** 四大规则与数据流建模利器——**业务规则分析（`10.9`）**、**DMN 决策表（`10.17`）**、**概念模型（`10.11`）** 与 **数据流图 DFD（`10.13`）**，将散落在自然语言中的多条件路由、定价与风控逻辑转化为零歧义、可直接测试的规格。

### 配套资产包（5 组件结构）
- **决策规则与 DFD 模板：** [templates/decision-rules-model-template.md](./templates/decision-rules-model-template.md)
- **DMN、规则与 DFD 指南：** [references/babok-dmn-rules-dfd-guide.md](./references/babok-dmn-rules-dfd-guide.md)
- **实战范例（eKYC 决策表）：** [references/worked-example-credit-dmn.md](./references/worked-example-credit-dmn.md)
- **命中策略静态配置：** [assets/dmn-hit-policies.json](./assets/dmn-hit-policies.json)
- **确定性校验脚本：** [scripts/validate_decision_rules.py](./scripts/validate_decision_rules.py)

### 不适用场景（负向路由）
- **不要用于** 绘制跨部门泳道 BPMN 2.0 `.drawio` 流程图 → 请调用 `ba-bpmn-architect`。
- **不要用于** 物理库表 3NF ERD 设计 → 请调用 `ba-erd-data-model`。

## 执行工作流
1. **划分定义型规则 vs. 行为型规则（`BR-xx` — 10.9）。**
2. **编写 DMN 决策表（`DMN-xx` — 10.17）：** 显式声明命中策略（`Unique / First / Priority / Any / Collect / Rule Order`），严格区分输入列与输出列。
3. **补充数据流图 DFD（外部实体、处理过程、数据存储、数据流）或概念模型：** 参照 [references/babok-dmn-rules-dfd-guide.md](./references/babok-dmn-rules-dfd-guide.md) 与 [references/worked-example-credit-dmn.md](./references/worked-example-credit-dmn.md)。
4. **确定性脚本校验：**
   ```bash
   python3 ./scripts/validate_decision_rules.py <path/to/decision-rules.md>
   ```

## Anti-Patterns 与业务红线
- **严禁将多条件判断埋在大段文字中而不用 DMN 决策表。**
- **严禁省略 DMN 命中策略（Hit Policy）。**
- **严禁 DFD 数据流绕过处理过程直接连接两个外部实体或两个数据存储。**

## 预期交付物
1. 经 [scripts/validate_decision_rules.py](./scripts/validate_decision_rules.py) 校验通过的业务规则、DMN 决策表与 DFD 规格书。
2. **下游衔接建议：** 直接衔接 `ba-srs-writer` 与 `ba-uat-test-suite`。
