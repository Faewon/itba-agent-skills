---
name: ba-release-readiness-training
description: >-
  适用于生产发布准备与运维交接。编写上线运维就绪评审（ORR-xx）检查表、灰度发布（Canary
  ）与特性开关（FeatureFlag）熔断回滚方案、分角色操作手册（SOP）与用户培训计划、护航
  作战室（Hypercare）L1/L2/L3 升级 SLA 及 Go/No-Go
  上线评审签字包。切勿用于数据迁移 ETL 映射（请用
  ba-data-migration-cutover）或 UAT
  用例（请用ba-uat-test-suite）。
license: MIT
compatibility: Designed for AI coding agents supporting the agentskills.io 5-component specification
metadata:
  author: itba-agent-skills
  version: "1.1.0"
  language: zh
  category: business-analysis
---

# 上线就绪评审、SOP、培训与护航计划（`ORR-xx`）

## 切勿使用本技能的场景
- 历史数据 ETL 映射与 `0.00` 财务割接对账 -> 请用 `ba-data-migration-cutover`。
- UAT 测试用例与 RTM 签收 -> 请用 `ba-uat-test-suite`。
- 上线后 90 天平衡计分卡价值评估 -> 请用 `ba-solution-evaluation`。

## 输入调研关卡
确认：(1) 目标上线窗口与灰度批次，(2) 需培训与 SOP 的角色清单，(3) 护航期时长（`14–30 天`），(4) Go/No-Go 评审签字人。缺失信息标注 `[待确认]`。

## 执行工作流
1. **编制运维就绪检查表（`ORR-xx`）：** 依据 [references/orr-hypercare-sop-guide.md](./references/orr-hypercare-sop-guide.md) 与 [assets/orr-readiness-checklist.json](./assets/orr-readiness-checklist.json) 核验监控、权限、演练与签批。
2. **制定灰度、特性开关与熔断（Kill-Switch）：** 填充 [templates/release-readiness-template.md](./templates/release-readiness-template.md)，规定 `5% -> 25% -> 100%` 放量与自动回退条件。
3. **完善分角色 SOP、培训与 L1/L2/L3 护航 SLA：** 参见 [references/worked-example-ekyc-golive-orr.md](./references/worked-example-ekyc-golive-orr.md)。
4. **确定性脚本校验：**
   ```bash
   python3 ./scripts/validate_release_readiness.py <path/to/release-readiness.md>
   ```

## Anti-Patterns 与业务红线
- **严禁核心客流无灰度/无特性开关熔断直接 100% 全量发布。**
- **严禁跳过一线客服与运营 SOP 实操培训。**
- **严禁护航支持缺少量化响应 SLA（如 `P1 <= 15 分钟`）。**
- **严禁杜撰发布日期与审批人：** 未确认项标注 `[待确认]`。

## 预期交付物
1. 通过 [scripts/validate_release_readiness.py](./scripts/validate_release_readiness.py) 校验的上线就绪与护航计划（`ORR-xx`）。
