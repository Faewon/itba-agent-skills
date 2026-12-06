---
name: ba-gap-ooa
description: >-
  适用于"差距分析"、"GAP
  分析"、"现状目标对比"、"面向对象分析"、"OOA"、"领域对象建模"、"GAP
  analysis"、"As-Is To-Be"、"domain objects"。执行 5 维度
  ITBA 差距分析（As-Is 现状 vs. To-Be
  目标，完整覆盖流程、系统、数据、集成、人员与运营培训）以及 5 步面向对象分析（OOA：领域对象
  、属性、方法/行为、关系、参与者与候选功能），严格分离外部参与者（Actor）与领域对象（Dom
  ain Object）。
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: "1.1.0"
  category: business-analysis
  sdlc_phase: phase-2-analysis
---

# 5 维度差距分析（GAP）与面向对象分析（OOA）专家

## 定位与适用场景
用于在需求分析阶段（Phase 2）将业务现状（As-Is）与目标蓝图（To-Be）进行结构化拆解，通过 **5 维度 GAP 分析** 确保不遗漏数据治理、外部集成与人员培训缺口，并运用 **5 步 OOA 领域对象分析** 为下游 BRD、ERD 数据建模、状态机和 API 设计奠定清晰的对象模型基础。

### 配套资产包（5 组件结构）
- **GAP & OOA 模板：** [templates/gap-ooa-template.md](./templates/gap-ooa-template.md)
- **5 维度 GAP 与 OOA 规则手册：** [references/gap-5-dimensions-ooa.md](./references/gap-5-dimensions-ooa.md)
- **静态规则配置：** [assets/gap-ooa-rules-config.json](./assets/gap-ooa-rules-config.json)
- **确定性校验脚本：** [scripts/validate_gap_ooa.py](./scripts/validate_gap_ooa.py)

### 不适用场景（负向路由）
- **不要用于** 绘制 BPMN 2.0 `.drawio` 泳道图 → 请调用 `ba-bpmn-architect`。
- **不要用于** 编写物理级数据库 ERD 与 SQL 字段类型字典 → 请调用 `ba-erd-data-model`。

## 执行工作流

1. **5 维度差距分析（`GAP-01..`）：**
   - 严格覆盖 [references/gap-5-dimensions-ooa.md](./references/gap-5-dimensions-ooa.md) 定义的全部 5 个维度：
     1. **流程（Process）**
     2. **系统与功能（System）**
     3. **数据（Data）**
     4. **集成与接口（Integration）**
     5. **人员、运营与培训（People & Operations / Training）**
   - 每行必须明确 As-Is 现状、To-Be 目标、识别差距与落地方案。

2. **5 步面向对象分析（OOA）：**
   - **区分参与者（Actors）与领域对象（Domain Objects）：** 参与者是与系统交互的外部角色或外部系统（如客户、审核员、OCR 引擎），领域对象是系统内被持久化与管理的核心业务实体（如申请单、账户、审计记录）。
   - **定义核心领域对象表：** 为每个对象列出关键 **属性（Attributes）** 与 **方法/行为（Methods/Behaviors）**，严禁留空。
   - **梳理对象关系与候选系统功能：** 为后续 `FR-xx` 与 `UC-xx` 提供直接输入。

3. **确定性脚本校验：**
   ```bash
   python3 ./scripts/validate_gap_ooa.py <path/to/gap-ooa.md>
   ```
   确认 5 大维度全部覆盖、每个 OOA 对象均包含非空属性与方法、且存在独立参与者区分，退出码为 `0`。

## Anti-Patterns 与业务红线
- **严禁只分析系统功能而忽略数据、集成或人员培训维度：** 缺少任何 1 个维度都会导致上线运维灾难。
- **严禁把参与者（Actor）混作领域对象（Object）：** 例如把“运营审核员的操作界面”当成领域实体，或让核心实体缺乏行为方法。
- **严禁 OOA 表格出现空属性或空方法：** 没有状态属性的不是持久实体，没有业务行为的只是静态字典表。

## 预期交付物
1. 经 [scripts/validate_gap_ooa.py](./scripts/validate_gap_ooa.py) 校验通过的 5 维度 GAP 分析与 OOA 领域模型文档。
2. **下游衔接建议：** 进入 `ba-bpmn-architect` 绘制作业泳道图，或进入 `ba-brd-writer` / `ba-erd-data-model`。
