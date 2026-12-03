---
name: ba-usecase-spec
description: >-
  生成符合 UML 规范的 PlantUML 用例图（严格区分 <<include>>、<<extend>> 与泛化关系）
  以及标准 13 要素用例规格说明书（UC-xx），清晰分离触发条件（Trigger）与前置条件
  （Pre-Condition）、备选流程（4a）与异常流程（E1），并由确定性脚本校验。适用于
  "用例图"、"用例规格说明书"、"UC 规格"、"include 和 extend"、"主流程异常流程"、
  "use case diagram"、"use case spec"。
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: \"1.1.0\"
  category: functional-spec
  sdlc_phase: phase-3-functional-spec
---

# UML 用例图与 13 要素用例规格专家

## 定位与适用场景
将功能需求（`FR-xx`）具象化为研发与测试团队可直接落地的 **PlantUML 用例图** 与 **标准 13 字段用例规格说明书（`UC-xx`）**，明确参与者与系统的步步交互、业务分支与异常处理，从根本上消灭“把登录画成 `<<include>>`”等常见 UML 反模式。

### 配套资产包（5 组件结构）
- **用例图模板：** [templates/usecase-diagram-template.puml](./templates/usecase-diagram-template.puml)
- **用例规格模板：** [templates/usecase-spec-template.md](./templates/usecase-spec-template.md)
- **UML 用例与 13 要素规范：** [references/usecase-rules-template.md](./references/usecase-rules-template.md)
- **13 要素 Schema 配置：** [assets/usecase-13-fields-schema.json](./assets/usecase-13-fields-schema.json)
- **确定性校验脚本：** [scripts/validate_usecase_spec.py](./scripts/validate_usecase_spec.py)

### 不适用场景（负向路由）
- **不要用于** 编写敏捷迭代卡片（As a / I want / so that）→ 请调用 `ba-user-story`。
- **不要用于** 绘制对象状态生命周期图 → 请调用 `ba-uml-state-activity`。

## 执行工作流

1. **绘制规范 PlantUML 用例图：**
   - 基于 [templates/usecase-diagram-template.puml](./templates/usecase-diagram-template.puml) 界定系统边界框（`rectangle`）、主次参与者（Actors）与用例椭圆。
   - **严格区分关系语义：**
     - `<<include>>`（实心必须调用的子用例，箭头从主用例指向公共子用例，**绝不指向“登录”**——已登录属于前置条件 Pre-Condition！）。
     - `<<extend>>`（可选/条件触发的扩展用例，箭头从扩展用例指向基础用例）。

2. **编写标准 13 字段用例规格（`UC-01..`）：**
   - 遵循 [references/usecase-rules-template.md](./references/usecase-rules-template.md) 与 [templates/usecase-spec-template.md](./templates/usecase-spec-template.md)，每个 `UC-xx` 必须完整包含：用例编号与名称、溯源 `FR/BR`、参与者（Actor）、触发条件（Trigger）、前置条件（Pre-Condition）、后置条件（Post-Condition）、主流程（Main Flow）、备选流程（Alternative Flow `4a`）、异常流程（Exception Flow `E1`）及业务规则/非功能约束。

3. **确定性脚本校验闭环：**
   ```bash
   python3 ./scripts/validate_usecase_spec.py <path/to/usecase-spec.md> <path/to/usecase.puml>
   ```
   确认每个 `UC-xx` 六大核心必填域齐全，且 PlantUML 不存在 `<<include>> 登录` 反模式，退出码为 `0`。

## Anti-Patterns 与业务红线
- **严禁在用例图中把业务用例 `<<include>>` 到“登录（Login）”：** 登录认证是会话级前置条件（`Pre-Condition: 参与者已通过身份认证`），不是每次业务操作必跑的子用例。
- **严禁混淆触发条件（Trigger）与前置条件（Pre-Condition）：** 前置条件是开始前已成立的状态（如“用户已登录且账户正常”），触发条件是启动用例的瞬时动作（如“用户点击【提交申请】按钮”）。
- **严禁缺少异常流程（Exception Flow）：** 网络超时、余额不足、校验失败、外部接口报错必须给出明确的系统恢复动作与提示。

## 预期交付物
1. 经 [scripts/validate_usecase_spec.py](./scripts/validate_usecase_spec.py) 校验通过的用例图 `.puml` 与 13 要素用例规格 `.md`。
2. **下游衔接建议：** 进入 `ba-uml-state-activity`、`ba-screen-ui-spec` 或 `ba-api-integration-spec`。
