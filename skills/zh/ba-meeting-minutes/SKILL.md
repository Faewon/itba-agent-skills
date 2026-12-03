---
name: ba-meeting-minutes
description: >-
  将原始需求调研笔记或会议记录转化为可审计的 ITBA 会议纪要（MoM），包含参会人、
  现状/目标（As-Is/To-Be）摘要、带编号的已确认决策（DEC-xx）、可追踪行动项
  （具名负责人 + 具体截止日期）、待确认问题（OQ-xx）及面向客户的确认邮件草稿。
  适用于整理原始笔记、会议纪要、调研总结与发送确认邮件（"会议纪要"、"MoM"、
  "确认邮件"、"调研记录整理"、"meeting minutes"、"confirmation email"）。
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: \"1.1.0\"
  category: discovery-elicitation
  sdlc_phase: phase-1-initiation
---

# ITBA 会议纪要（MoM）与确认邮件专家

## 定位与适用场景
将杂乱的会议速记、语音转写文本或需求讨论碎片，快速沉淀为 **可审计、可追溯的正式会议纪要（MoM）**，明确区分“已拍板决策（`DEC-xx`）”与“未决问题（`OQ-xx`）”，为每条行动项绑定具名负责人与精确日期，并附带可直接发送给干系人的 **客户确认邮件草稿**，防范口头承诺扯皮。

### 配套资产包（5 组件结构）
- **会议纪要模板：** [templates/mom-template.md](./templates/mom-template.md)
- **纪要编写规范：** [references/elicitation-template.md](./references/elicitation-template.md)
- **行业实战范例：** [references/worked-example-mom.md](./references/worked-example-mom.md)
- **静态治理配置：** [assets/mom-governance-config.json](./assets/mom-governance-config.json)
- **确定性校验脚本：** [scripts/validate_mom.py](./scripts/validate_mom.py)

### 不适用场景（负向路由）
- **不要用于** 会前调研准备与访谈提纲 → 请调用 `ba-elicitation-plan`。
- **不要用于** 正式编写包含 `OBJ/BR/FR/NFR` 的 BRD → 请调用 `ba-brd-writer`。

## 执行工作流

1. **提炼会议元数据与业务脉络：**
   - 记录会议主题、日期、参会人（含缺席人）、现状痛点（As-Is）与目标共识（To-Be）。未提供信息一律标注 `[待确认]`。

2. **严格区分已确认决策（`DEC-xx`）与待确认问题（`OQ-xx`）：**
   - **`DEC-xx`：** 会上由具备权限的干系人明确拍板的业务规则、范围或方案，须注明决策人与生效影响。
   - **`OQ-xx`：** 会上存在分歧、缺少数据或决策人缺席而悬而未决的议题，必须指定跟进人与答复期限。

3. **编制带刚性责任人的行动项表（Action Items）：**
   - 每行必须包含：**具名负责人**（不得只写“技术团队”或“运营部”）与 **具体日期**（如 `2026-05-15` 或 `5月15日`，若未知则写 `[待确认]`，严禁写“尽快”、“下周”、“ASAP”）。

4. **起草客户确认邮件（Confirmation Email Draft）：**
   - 遵循 [references/elicitation-template.md](./references/elicitation-template.md) 写出结构清晰的邮件主题、核心共识摘要、待反馈清单及默认确认时限（如 48 小时内无异议视为确认）。参考 [references/worked-example-mom.md](./references/worked-example-mom.md)。

5. **确定性脚本校验：**
   ```bash
   python3 ./scripts/validate_mom.py <path/to/mom.md>
   ```
   确保存在 `DEC-xx`、`OQ-xx`、合规的行动项表及确认邮件草稿，退出码为 `0`。

## Anti-Patterns 与业务红线
- **严禁模糊截止时间：** 绝对禁止在行动项日期列填写“尽快”、“下周”、“ASAP”、“TBD”——必须为具体日期或显式 `[待确认]`。
- **严禁泛指团队作为负责人：** 不得仅写“研发团队”、“法务部”等集体名词，必须落实到具体姓名/岗位（或标 `[待确认]`）。
- **严禁把单方提议写成已确认决策：** 未获对应权限人同意的意见必须归入 `OQ-xx`，不可伪装成 `DEC-xx`。
- **严禁漏写确认邮件草稿：** 每次调研会议必须以书面确认邮件闭环。

## 预期交付物
1. 经 [scripts/validate_mom.py](./scripts/validate_mom.py) 验证通过的正式会议纪要与客户确认邮件草稿。
2. **下游衔接建议：** 基于已确认的 `DEC-xx` 基线进入 `ba-gap-ooa`、`ba-bpmn-architect` 或 `ba-brd-writer`。
