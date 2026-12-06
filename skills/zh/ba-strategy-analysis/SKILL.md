---
name: ba-strategy-analysis
description: >-
  适用于"战略分析"、"BACCM"、"SWOT 分析"、"根因分析 5个为什么
  鱼骨图"、"商业模式画布"、"企业就绪度"、"过渡需求 TRN"。执行 BABOK v3
  战略分析，覆盖 BACCM 六大核心概念（变更、需求、解决方案、干系人、价值、上下文）、现状分析
  （6.1）、目标状态定义（6.2）、商业模式画布 BMC、SWOT 四象限分析、业务能力地图（C
  AP-xx）、根因分析（5个为什么与鱼骨图）、企业就绪度评估、变革战略（6.4）以及过渡需求（T
  RN-xx），经 scripts/validate_strategy_analysis.py
  校验。
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: "1.1.0"
  category: strategy-analysis
  sdlc_phase: phase-0-strategy
---

# BABOK v3 战略分析、BACCM 与变革战略专家（第 2 & 6 章）

## 定位与适用场景
在进入软件需求编写前落地 **BABOK® Guide v3 第 2 章（BACCM™ 与过渡需求）** 及 **第 6 章（任务 `6.1`, `6.2`, `6.4`）**，通过根因分析、SWOT、能力地图与企业就绪度评估锁定真正业务痛点，并定义上线过渡期必备的 **过渡需求（`TRN-xx`）**。

### 配套资产包（5 组件结构）
- **战略分析模板：** [templates/strategy-analysis-template.md](./templates/strategy-analysis-template.md)
- **BACCM 与战略分析指南：** [references/babok-strategy-baccm-guide.md](./references/babok-strategy-baccm-guide.md)
- **实战范例（eKYC 战略分析）：** [references/worked-example-ekyc-strategy.md](./references/worked-example-ekyc-strategy.md)
- **静态战略配置：** [assets/baccm-strategy-config.json](./assets/baccm-strategy-config.json)
- **确定性校验脚本：** [scripts/validate_strategy_analysis.py](./scripts/validate_strategy_analysis.py)

### 不适用场景（负向路由）
- **不要用于** 详细财务 ROI/NPV/TCO 测算与供应商 RFP 评分 → 请调用 `ba-business-case-value`。
- **不要用于** 量化风险登记册 `RSK-xx` → 请调用 `ba-risk-analysis`。

## 执行工作流
1. **BACCM™ 六大核心概念框架：** 完整界定变更、需求、解决方案、干系人、价值（有形/无形）与上下文。
2. **现状分析、根因分析与 SWOT（6.1, 10.40, 10.46）：** 用 **5个为什么（5 Whys）** / **鱼骨图** 定位根因，完整输出优势、劣势、机会、威胁四象限。
3. **目标状态、企业就绪度与过渡需求（6.2, 6.4）：** 评估组织文化/技能/运维就绪度，明确 **过渡需求（`TRN-xx`）**（数据转换、并行运行、全员培训）。参照 [references/babok-strategy-baccm-guide.md](./references/babok-strategy-baccm-guide.md) 与 [references/worked-example-ekyc-strategy.md](./references/worked-example-ekyc-strategy.md)。
4. **确定性脚本校验：**
   ```bash
   python3 ./scripts/validate_strategy_analysis.py <path/to/strategy-analysis.md>
   ```

## Anti-Patterns 与业务红线
- **严禁跳过根因分析直接罗列软件功能。**
- **严禁遗漏过渡需求（`TRN-xx`）与企业就绪度评估。**
- **严禁虚构基准指标：** 未知数据标为 `[待确认]`。

## 预期交付物
1. 经 [scripts/validate_strategy_analysis.py](./scripts/validate_strategy_analysis.py) 验证通过的战略分析与变革战略书。
2. **下游衔接建议：** 进入 `ba-risk-analysis`、`ba-business-case-value` 或 `ba-brd-writer`。
