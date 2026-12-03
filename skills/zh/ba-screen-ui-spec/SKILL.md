---
name: ba-screen-ui-spec
description: >-
  编写面向前后端研发的页面交互与 UI 规格说明书（SCR-xx），包含 ASCII/Markdown 布局草图、
  全部 5 种强制 UI 状态（空状态、加载中、有数据/成功、错误异常、禁用/只读）、完整 10 列
  字段校验矩阵（必填、长度/正则格式、敏感脱敏、行内错误提示）以及带防抖防连点与 UC-xx/API-xx
  绑定的按钮事件表。适用于"画面规格"、"页面 UI 规格"、"字段校验表"、"界面交互文档"、
  "screen spec"、"UI spec"、"SCR-xx"。
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: \"1.1.0\"
  category: technical-design
  sdlc_phase: phase-4-technical-design
---

# 页面 UI 规格与字段校验矩阵专家（SCR-xx）

## 定位与适用场景
消除前后端开发对页面交互的“脑补空间”，为每个界面（`SCR-xx`）提供精确到字段级校验规则、脱敏显示、按钮防抖防重、以及全部 **5 种页面状态** 的开发级 UI 规格说明书。

### 配套资产包（5 组件结构）
- **页面规格模板：** [templates/screen-spec-template.md](./templates/screen-spec-template.md)
- **5 大状态与字段校验规范：** [references/ui-validation-states-rules.md](./references/ui-validation-states-rules.md)
- **实战范例（eKYC 画面规格）：** [references/worked-example-ekyc-screen.md](./references/worked-example-ekyc-screen.md)
- **常用字段校验预设库：** [assets/field-validation-presets.json](./assets/field-validation-presets.json)
- **确定性校验脚本：** [scripts/validate_screen_spec.py](./scripts/validate_screen_spec.py)

### 不适用场景（负向路由）
- **不要用于** 生成可在浏览器点击切换 5 状态的独立 HTML 线框原型 → 请调用 `ba-wireframe-prototype`。
- **不要用于** 编写服务端 OpenAPI YAML 接口契约 → 请调用 `ba-api-integration-spec`。

## 执行工作流

1. **定义画面元数据与 ASCII 布局草图：**
   - 分配唯一 `SCR-xx` 编号，关联上游 `FR-xx` / `UC-xx`，绘制简洁清晰的线框结构图。

2. **强制覆盖 5 种 UI 状态：**
   - 必须逐一写明 **① 空状态（Empty）**、**② 加载中/骨架屏（Loading）**、**③ 有数据/正常成功（Populated/Success）**、**④ 错误/异常（Error）**、**⑤ 禁用/只读（Disabled/Read-Only）** 的界面表现与交互兜底。

3. **编制完整字段校验矩阵：**
   - 参照 [assets/field-validation-presets.json](./assets/field-validation-presets.json) 与 [references/ui-validation-states-rules.md](./references/ui-validation-states-rules.md)，列出每个字段的类型、**必填**、**长度/格式正则**、默认值/脱敏策略及精确的 **错误提示文案**。

4. **定义按钮与事件动作表（含防抖防重复提交）：**
   - 绑定具体 `BTN-xx`、`UC-xx` / `API-xx`，明确 **防抖 / 防重复提交（500ms Debounce + 按钮置灰转圈 Spinner）** 及成功/失败后的页面跳转。参考 [references/worked-example-ekyc-screen.md](./references/worked-example-ekyc-screen.md)。

5. **确定性脚本校验闭环：**
   ```bash
   python3 ./scripts/validate_screen_spec.py <path/to/screen-spec.md>
   ```
   确保 `SCR-xx`、5 大 UI 状态、字段校验表关键列及按钮防抖绑定全部通过，退出码为 `0`。

## Anti-Patterns 与业务红线
- **严禁只画“有数据成功态”：** 漏写空状态、加载骨架屏、接口报错态或只读态必然造成前端返工。
- **严禁省略错误提示文案与防重提交机制：** 涉及资金或表单提交的按钮必须强制防连点 + 幂等键。
- **严禁前端明文回显敏感 PII：** 身份证号、银行卡号等字段在只读/列表态须明确脱敏掩码规则（如 `************1234`）。

## 预期交付物
1. 经 [scripts/validate_screen_spec.py](./scripts/validate_screen_spec.py) 验证通过的页面 UI 规格说明书。
2. **下游衔接建议：** 进入 `ba-wireframe-prototype` 生成可交互低保真 HTML 原型，或进入 `ba-api-integration-spec`。
