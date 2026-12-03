---
name: ba-elicitation-plan
description: >-
  在干系人访谈或需求工作坊召开前，编制结构化的需求调研计划（Elicitation Plan）、
  会前资料分析与缺口记录（Pre-Interview Document Gap Log）、BABOK 需求获取技术选型矩阵，
  以及按角色分组的开放式追问问题库（发起人、运营/风控/合规、IT/核心系统）。适用于
  "准备访谈问题"、"制定需求调研计划"、"规划需求工作坊"、"会前文档分析"、"应该问业务方什么问题"、
  "prepare interview questions"、"elicitation plan"。
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: \"1.1.0\"
  category: discovery-elicitation
  sdlc_phase: phase-1-initiation
---

# 需求调研计划与角色化访谈指南

## 定位与适用场景
在召开需求工作坊或干系人一对一访谈之前，帮助 ITBA 系统梳理已有资料中的信息缺口，依据 BABOK 选择最匹配的调研技法（访谈、工作坊、文档分析、跟岗观察、原型验证），并针对不同干系人画像设计 **开放式、深挖式提问清单（`Q-xx`）**，杜绝低效的是非封闭式提问。

### 配套资产包（5 组件结构）
- **调研计划模板：** [templates/elicitation-plan-template.md](./templates/elicitation-plan-template.md)
- **BABOK 调研技术选型指南：** [references/babok-elicitation-techniques.md](./references/babok-elicitation-techniques.md)
- **行业实战范例（eKYC 调研计划）：** [references/worked-example-ekyc-elicitation.md](./references/worked-example-ekyc-elicitation.md)
- **静态技术选型矩阵：** [assets/babok-technique-matrix.json](./assets/babok-technique-matrix.json)
- **确定性校验脚本：** [scripts/validate_elicitation_plan.py](./scripts/validate_elicitation_plan.py)

### 不适用场景（负向路由）
- **不要用于** 会议召开后的纪要整理、行动项跟踪与确认邮件 → 请调用 `ba-meeting-minutes`。
- **不要用于** 干系人四象限权力-利益登记册 → 请调用 `ba-stakeholder-scope`。

## 执行工作流

1. **明确调研目标与范围：**
   - 提炼本次调研要补齐的业务目标、流程瓶颈、监管红线与接口约束，未知信息标注 `[待确认]`。

2. **会前资料分析与缺口记录（Pre-Interview Document Gap Log）：**
   - 审阅现有 SOP、旧系统截图、合规制度或需求简报，逐项记录已有事实与关键空白（`DG-01..`），绝不把已在文档里写清的基础问题搬到会上浪费高管时间。

3. **选择 BABOK 调研技法与排期表：**
   - 参照 [assets/babok-technique-matrix.json](./assets/babok-technique-matrix.json) 与 [references/babok-elicitation-techniques.md](./references/babok-elicitation-techniques.md) 为每类干系人安排对应技法、时长与产出目标。

4. **设计按角色分组的开放式问题库（`Q-01..`）：**
   - 至少覆盖 **管理层/发起人**、**运营/风控/合规**、**IT/核心系统** 三类视角。
   - 所有问题优先以 *"如何..."*、*"在什么条件下..."*、*"请描述..."*、*"如果出现异常会怎么处理..."* 等开放式句式引导，保持封闭式是非题比例 `<= 40%`。
   - 参考 [references/worked-example-ekyc-elicitation.md](./references/worked-example-ekyc-elicitation.md)。

5. **确定性脚本校验：**
   ```bash
   python3 ./scripts/validate_elicitation_plan.py <path/to/elicitation-plan.md>
   ```
   确保章节齐全、`Q-xx` 均映射到明确角色且封闭式问题占比未超标，退出码为 `0`。

## Anti-Patterns 与业务红线
- **严禁堆砌封闭式/诱导性是非题：** 避免问 *"你们是不是需要一个审核按钮？"*，应改为 *"目前一笔异常申请是如何从提交走向人工复核并最终裁决的？"*。
- **严禁用同一套问题问所有角色：** 不得拿 API 超时细节问高管，也不得拿年度战略 ROI 问一线运营专员。
- **严禁裸考开会：** 必须先做会前文档缺口梳理（Document Gap Log），带着假设与缺口进场。

## 预期交付物
1. 经 [scripts/validate_elicitation_plan.py](./scripts/validate_elicitation_plan.py) 验证通过的完整需求调研计划与问题库。
2. **下游衔接建议：** 访谈结束后调用 `ba-meeting-minutes` 输出带 `DEC-xx` / `OQ-xx` 的会议纪要。
