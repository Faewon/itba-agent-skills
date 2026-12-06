---
name: ba-solution-evaluation
description: >-
  适用于"解决方案评估"、"上线后 KPI 复盘"、"平衡计分卡"、"方案局限
  SLIM"、"企业局限 ELIM"、"价值实现评估"。执行覆盖 BABOK v3 第 8 章全部
  5 项任务的上线后解决方案评估：衡量方案绩效（8.1）、分析绩效指标（8.2）、评估方案局限（8
  .3：SLIM-xx）、评估企业局限（8.4：ELIM-xx 含文化/组织/运营）以及提出提升价
  值建议（8.5：优化、组织变革、消除浪费或下线退役，严格遵循沉没成本 Sunk Cost
  纪律），结合四维平衡计分卡（10.3），经
  scripts/validate_solution_eval.py 校验。
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: "1.1.0"
  category: solution-evaluation
  sdlc_phase: phase-8-post-launch
---

# BABOK v3 上线后解决方案评估与价值实现专家（第 8 章）

## 定位与适用场景
在系统上线（或灰度试点）后落地 **BABOK® Guide v3 第 8 章全部 5 项任务（`8.1`–`8.5`）**：在 **四维平衡计分卡（`10.3`）** 上核查实际与目标偏差，严格区分系统内部的 **方案局限（`SLIM-xx`）** 与组织外部的 **企业局限（`ELIM-xx`）**，并排除 **沉没成本（Sunk Cost）** 干扰给出客观的价值提升建议。

### 配套资产包（5 组件结构）
- **解决方案评估模板：** [templates/solution-evaluation-template.md](./templates/solution-evaluation-template.md)
- **BABOK 第 8 章与平衡计分卡指南：** [references/babok-solution-evaluation-guide.md](./references/babok-solution-evaluation-guide.md)
- **实战范例（eKYC 上线 90 天复盘）：** [references/worked-example-ekyc-postlaunch-eval.md](./references/worked-example-ekyc-postlaunch-eval.md)
- **平衡计分卡静态配置：** [assets/balanced-scorecard-config.json](./assets/balanced-scorecard-config.json)
- **确定性校验脚本：** [scripts/validate_solution_eval.py](./scripts/validate_solution_eval.py)

### 不适用场景（负向路由）
- **不要用于** 上线前用户验收测试 → 请调用 `ba-uat-test-suite`。
- **不要用于** 立项前财务投资测算 → 请调用 `ba-business-case-value`。

## 执行工作流
1. **四维平衡计分卡绩效测量与分析（8.1, 8.2, 10.3）：** 完整覆盖 **财务、客户、业务流程、学习与成长** 四个维度并量化目标、实际与偏差。
2. **评估内部方案局限（`SLIM-xx` — 8.3）：** 诊断软件缺陷、性能瓶颈与体验卡点。
3. **评估外部企业局限（`ELIM-xx` — 8.4）：** 诊断组织文化、考核激励错位、部门壁垒与培训缺口。
4. **提出价值提升建议（8.5）：** 严守 **沉没成本（Sunk Cost）** 中立原则，明确优化、组织变革或下线退役方案。参照 [references/babok-solution-evaluation-guide.md](./references/babok-solution-evaluation-guide.md) 与 [references/worked-example-ekyc-postlaunch-eval.md](./references/worked-example-ekyc-postlaunch-eval.md)。
5. **确定性脚本校验：**
   ```bash
   python3 ./scripts/validate_solution_eval.py <path/to/solution-evaluation.md>
   ```

## Anti-Patterns 与业务红线
- **严禁只怪软件代码而忽略企业局限（`ELIM-xx`）。**
- **严禁陷入沉没成本谬误（Sunk Cost Fallacy）继续向低效系统追加预算。**
- **严禁缺失平衡计分卡四维中的任意一维。**

## 预期交付物
1. 经 [scripts/validate_solution_eval.py](./scripts/validate_solution_eval.py) 校验通过的上线后解决方案评估报告。
2. **下游衔接建议：** 获批优化项转入 `ba-change-request-impact` 或下一周期 `ba-strategy-analysis`。
