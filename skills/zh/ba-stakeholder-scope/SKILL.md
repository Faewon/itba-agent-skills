---
name: ba-stakeholder-scope
description: >-
  使用权力-利益四象限矩阵（Power-Interest Matrix）分析项目干系人，构建标准 10 列
  ITBA 干系人登记册（Stakeholder Register），并按客户端与运营后台清晰划分范围内
  （In-Scope）与范围外（Out-of-Scope）边界。适用于项目启动、干系人识别与项目范围
  界定（"干系人分析"、"干系人登记册"、"权力利益矩阵"、"项目范围"、"范围内范围外"、
  "stakeholder register"、"in-scope out-of-scope"）。
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: \"1.1.0\"
  category: discovery-elicitation
  sdlc_phase: phase-1-initiation
---

# 干系人分析与项目范围界定专家

## 定位与适用场景
用于在项目启动阶段（Phase 1）把模糊的业务背景结构化为严谨的 **10 列 ITBA 干系人登记册**（基于权力-利益四象限矩阵）与 **按渠道拆分的范围内/范围外边界表**，将客户端自助能力（Customer App / Web）与内部运营管理后台（Ops Portal）彻底分离，从源头遏制范围蔓延（Scope Creep）。

### 配套资产包（5 组件结构）
- **输出模板：** [templates/stakeholder-scope-template.md](./templates/stakeholder-scope-template.md)
- **10 列规范与象限策略指南：** [references/stakeholder-10-cols.md](./references/stakeholder-10-cols.md)
- **行业实战范例（数字银行 eKYC）：** [references/worked-example-ekyc.md](./references/worked-example-ekyc.md)
- **静态规则配置：** [assets/stakeholder-register-config.json](./assets/stakeholder-register-config.json)
- **确定性校验脚本：** [scripts/validate_stakeholder_register.py](./scripts/validate_stakeholder_register.py)

### 不适用场景（负向路由）
- **不要用于** 撰写具体访谈提纲与提问清单 → 请调用 `ba-elicitation-plan`。
- **不要用于** 整理原始会议纪要与确认邮件 → 请调用 `ba-meeting-minutes`。
- **不要用于** 编写完整 `OBJ/BR/FR/NFR` 业务需求文档 → 请调用 `ba-brd-writer`。

## 执行工作流

1. **输入完整性检查（Discovery Gate）：**
   - 识别项目背景、业务目标、参与角色及分期规划。
   - 若客户组织架构、人名或签字权未明，仍按 [templates/stakeholder-scope-template.md](./templates/stakeholder-scope-template.md) 输出完整框架，并将未知信息标为 `[待确认]`。

2. **编制标准 10 列干系人登记册：**
   - 严格遵循 [references/stakeholder-10-cols.md](./references/stakeholder-10-cols.md) 的 10 列定义：编号、干系人/角色、分类（内部/外部）、核心诉求、影响力（Power）、关注度（Interest）、管理象限、沟通策略、策略负责人（**仅限交付团队：PM / BA / Tech Lead / SA**）、风险与备注。
   - 参考 [references/worked-example-ekyc.md](./references/worked-example-ekyc.md) 与 [references/babok-11-roles-raci-personas.md](./references/babok-11-roles-raci-personas.md) 确保覆盖 BABOK v3 全部 11 类标准角色（发起人、合规法务、风控、运营审核、IT 团队与供应商）。

3. **定义渠道拆分的范围内 / 范围外边界：**
   - **范围内（In-Scope — Phase 1 MVP）：** 拆分为 **客户端（App/Web）** 与 **运营后台（Ops Portal）** 两张独立列表，避免将后台审核与权限管理混入客户端功能。
   - **范围外（Out-of-Scope — 排除或延至二期）：** 明确列出本期不做的功能与客观理由，防止后期无序加需求。

4. **确定性校验闭环：**
   - 将文档落盘后，务必执行：
     ```bash
     python3 ./scripts/validate_stakeholder_register.py <path/to/stakeholder-scope.md>
     ```
   - 确认 10 列结构完整、策略负责人不含客户/发起人等非交付角色、且范围内/范围外均存在，直到退出码为 `0`。

## Anti-Patterns 与业务红线
- **严禁将客户/发起人/CEO/供应商填入"策略负责人"列：** 策略负责人是执行沟通策略的 **项目交付团队成员（PM、BA、技术负责人、架构师）**，绝不能由外部客户担任。
- **严禁遗漏后台运营与合规角色：** 仅写终端用户与老板必然导致后期上线受阻（风控、合规、客服、运维必须纳入登记册）。
- **严禁省略范围外（Out-of-Scope）清单：** 没有明确的"不做列表"就没有范围护栏。
- **严禁将客户端与运营后台混为一谈：** 审核队列、RBAC、审计日志属于 Ops Portal，不得混入客户 App 清单。

## 预期交付物
1. 通过 [scripts/validate_stakeholder_register.py](./scripts/validate_stakeholder_register.py) 校验的 10 列干系人登记册与渠道拆分范围文档。
2. **下游衔接建议：** 进入 `ba-elicitation-plan` 制定角色化访谈计划，或进入 `ba-brd-writer` 编写 BRD。
