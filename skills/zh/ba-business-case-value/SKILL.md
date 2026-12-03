---
name: ba-business-case-value
description: >-
  编写 BABOK v3 商业论证（Business Case）、设计方案对比（任务 7.5 自研 Create vs. 采购
  COTS vs. 混合 Hybrid 及需求分配）、财务价值分析（任务 7.6 & 技术 10.20：ROI、NPV、IRR、
  投资回收期 Payback、总拥有成本 TCO）、加权决策矩阵（10.16）、估算（10.19）及供应商 RFP
  评估记分卡（10.49），经 scripts/validate_business_case.py 校验。适用于"商业论证"、
  "Business Case"、"ROI NPV IRR 财务测算"、"自研还是采购 build vs buy"、"供应商评估 RFP"。
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: \"1.1.0\"
  category: strategy-analysis
  sdlc_phase: phase-2-analysis
---

# BABOK v3 商业论证、设计方案与财务价值分析专家（任务 7.5–7.6）

## 定位与适用场景
落地 **BABOK® Guide v3 任务 7.5（定义设计方案）** 与 **7.6（分析潜在价值并推荐方案）**，整合 **商业论证（`10.7`）**、**决策分析（`10.16`）**、**财务分析（`10.20`）** 与 **供应商评估（`10.49`）**，用严谨的 TCO/ROI/NPV/IRR/Payback 数据与 100% 权重评分卡支撑管理层立项决策。

### 配套资产包（5 组件结构）
- **商业论证模板：** [templates/business-case-options-template.md](./templates/business-case-options-template.md)
- **财务公式与 RFP 指南：** [references/babok-financial-options-guide.md](./references/babok-financial-options-guide.md)
- **实战范例（eKYC 商业论证）：** [references/worked-example-ekyc-business-case.md](./references/worked-example-ekyc-business-case.md)
- **财务公式静态配置：** [assets/financial-formulas-config.json](./assets/financial-formulas-config.json)
- **确定性校验脚本：** [scripts/validate_business_case.py](./scripts/validate_business_case.py)

### 不适用场景（负向路由）
- **不要用于** 现状/目标 SWOT 与过渡需求分析 → 请调用 `ba-strategy-analysis`。
- **不要用于** 上线后实际 KPI 偏差复盘 → 请调用 `ba-solution-evaluation`。

## 执行工作流
1. **构建 `>= 2` 个备选方案 + 维持现状基线（`OPT-00`）：** 对比全自研（Create）、采购（Purchase/COTS）与混合方案（Hybrid）。
2. **完成财务指标测算（10.20）：** 列出 3–5 年 **TCO**、**ROI**、**NPV**、**IRR** 与 **投资回收期（Payback）**。
3. **加权决策矩阵与供应商评估（10.16 & 10.49）：** 严格确保各项评估准则权重之和等于 **`100%`**。
4. **给出明确推荐方案与权衡说明：** 参照 [references/babok-financial-options-guide.md](./references/babok-financial-options-guide.md) 与 [references/worked-example-ekyc-business-case.md](./references/worked-example-ekyc-business-case.md)。
5. **确定性脚本校验：**
   ```bash
   python3 ./scripts/validate_business_case.py <path/to/business-case.md>
   ```

## Anti-Patterns 与业务红线
- **严禁只列单一偏好方案：** 必须至少比较 2 个可行方案外加“维持现状（Do Nothing）”基线。
- **严禁加权矩阵权重总和不等于 `100%`。**
- **严禁虚构供应商报价或折现率：** 未确认数据一律标 `[待确认]`。

## 预期交付物
1. 经 [scripts/validate_business_case.py](./scripts/validate_business_case.py) 验证通过的商业论证与方案推荐书。
2. **下游衔接建议：** 获批后进入 `ba-brd-writer` 与 `ba-srs-writer`。
