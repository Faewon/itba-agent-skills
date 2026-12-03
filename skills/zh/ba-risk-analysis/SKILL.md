---
name: ba-risk-analysis
description: >-
  依据 BABOK v3 任务 6.3（风险评估）与技术 10.38（风险分析与管理）构建量化风险登记册
  （RSK-xx：可能性 x 影响 = 敞口评分）、风险容忍度阈值、五大官方 BABOK 风险应对策略
  （规避、转移、缓解、接受、增强）、具名负责人以及假设（ASM-xx）、约束（CON-xx）与依赖（DEP-xx）
  RAID 日志，经 scripts/validate_risk_register.py 校验。适用于"风险分析"、"风险登记册"、
  "风险缓解方案"、"RAID 日志"、"假设与约束清单"。
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: \"1.1.0\"
  category: risk-governance
  sdlc_phase: phase-0-strategy
---

# BABOK v3 风险评估与 RAID 登记册专家（任务 6.3 & 技术 10.38）

## 定位与适用场景
系统识别威胁业务价值的不确定性，通过 `可能性 × 影响 = 敞口评分` 量化分级，对照 **风险容忍度** 制定 **五大 BABOK 风险应对策略**，并严格分离假设（`ASM-xx`）、约束（`CON-xx`）与依赖（`DEP-xx`）。

### 配套资产包（5 组件结构）
- **风险登记册模板：** [templates/risk-register-template.md](./templates/risk-register-template.md)
- **风险评分与五大策略指南：** [references/babok-risk-treatments-guide.md](./references/babok-risk-treatments-guide.md)
- **实战范例（eKYC 风险评估）：** [references/worked-example-ekyc-risks.md](./references/worked-example-ekyc-risks.md)
- **评分矩阵静态配置：** [assets/risk-scoring-matrix.json](./assets/risk-scoring-matrix.json)
- **确定性校验脚本：** [scripts/validate_risk_register.py](./scripts/validate_risk_register.py)

### 不适用场景（负向路由）
- **不要用于** 基线签收后的 6 层变更请求影响评估 → 请调用 `ba-change-request-impact`。

## 执行工作流
1. **声明企业风险容忍度（Risk Tolerance）：** 明确保守/中性/进取容忍度及强制缓解阈值（如敞口 `>= 12`）。
2. **编制量化风险登记册（`RSK-01..`）：** 逐项计算 `可能性(1-5) × 影响(1-5) = 敞口评分`，选定 **规避 / 转移 / 缓解 / 接受 / 增强** 之一并落实具名负责人与应急措施。
3. **记录假设（`ASM-xx`）、约束（`CON-xx`）与依赖（`DEP-xx`）：** 参照 [references/babok-risk-treatments-guide.md](./references/babok-risk-treatments-guide.md) 与 [references/worked-example-ekyc-risks.md](./references/worked-example-ekyc-risks.md)。
4. **确定性脚本校验：**
   ```bash
   python3 ./scripts/validate_risk_register.py <path/to/risk-register.md>
   ```

## Anti-Patterns 与业务红线
- **严禁列出风险却无合法应对策略或无具名负责人。**
- **严禁 `可能性 × 影响 != 敞口评分` 出现算术错误。**
- **严禁混淆假设（`ASM-xx`）与硬性约束（`CON-xx`）。**

## 预期交付物
1. 经 [scripts/validate_risk_register.py](./scripts/validate_risk_register.py) 验证通过的风险登记册与 RAID 清单。
2. **下游衔接建议：** 输入 `ba-strategy-analysis` 与 `ba-business-case-value`。
