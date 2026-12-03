---
name: ba-wireframe-prototype
description: >-
  基于页面规格说明书（SCR-xx）生成零外链、可离线双击运行的低保真可交互 HTML 线框原型，
  内置实时 5 状态切换工具栏（有数据/成功、空状态、加载中、错误异常、禁用只读）、单色线框
  建筑风格与内联 BA 可追溯批注（FR-xx、BR-xx），经 scripts/validate_wireframe_html.py
  确定性校验。适用于"HTML 线框图"、"可交互原型"、"低保真原型"、"页面点击演示"、
  "HTML wireframe"、"interactive prototype"。
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: \"1.1.0\"
  category: technical-design
  sdlc_phase: phase-4-technical-design
---

# 离线可交互低保真 HTML 线框原型专家

## 定位与适用场景
把抽象的页面规格（`SCR-xx`）直接渲染为单文件、零外部 CDN 依赖、双击即可在任意浏览器演示的 **可交互低保真 HTML 线框图**，让业务方、产品经理与研发在评审会上实时切换查看全部 **5 种页面状态**，提前暴露交互盲区。

### 配套资产包（5 组件结构）
- **HTML 线框模板：** [templates/wireframe-template.html](./templates/wireframe-template.html)
- **低保真线框设计原则：** [references/wireframe-lofi-rules.md](./references/wireframe-lofi-rules.md)
- **实战范例说明：** [references/worked-example-ekyc-wireframe.md](./references/worked-example-ekyc-wireframe.md)
- **线框配色与规范 Token：** [assets/wireframe-tokens-config.json](./assets/wireframe-tokens-config.json)
- **确定性 HTML 校验脚本：** [scripts/validate_wireframe_html.py](./scripts/validate_wireframe_html.py)

### 不适用场景（负向路由）
- **不要用于** 编写详尽的 10 列字段正则与错误码文档 → 请先调用 `ba-screen-ui-spec`。
- **不要用于** 高保真视觉 UI 品牌设计或生产前端代码。

## 执行工作流

1. **采用单文件零外链架构：**
   - 全部 CSS 与 Vanilla JS 必须内联在单个 `.html` 文件中，**严禁引入任何 `http://` 或 `https://` 外部 CDN 脚本/样式表**，确保内网/离线环境稳定打开。

2. **内置 5 状态实时切换器（`data-state`）：**
   - 基于 [templates/wireframe-template.html](./templates/wireframe-template.html) 完整实现 5 个 `data-state` 面板：`success`（有数据/成功）、`empty`（空状态）、`loading`（加载骨架屏）、`error`（字段与系统错误）、`readonly`（只读脱敏态）。

3. **附带侧边 BA 追溯批注栏：**
   - 标明 `SCR-xx`、`FR-xx`、`BR-xx`、`API-xx` 对应关系、按钮防抖策略及待确认项 `[待确认]`。参考 [references/wireframe-lofi-rules.md](./references/wireframe-lofi-rules.md) 与 [references/worked-example-ekyc-wireframe.md](./references/worked-example-ekyc-wireframe.md)。

4. **确定性脚本校验闭环：**
   ```bash
   python3 ./scripts/validate_wireframe_html.py <path/to/wireframe.html>
   ```
   确认存在 `SCR-xx`、5 个 `data-state` 面板齐全且 0 处外部 CDN 引用，退出码为 `0`。

## Anti-Patterns 与业务红线
- **严禁引用外部 CDN 资源（如 Tailwind CDN、Google Fonts、unpkg）：** 企业内网或离线评审会直接白屏失效。
- **严禁缺失任意一个 `data-state` 面板：** 5 种 UI 状态必须全部可点击切换演示。
- **严禁过度装饰色彩干扰评审焦点：** 坚持灰度低保真风格，仅在报错态使用警示红框。

## 预期交付物
1. 经 [scripts/validate_wireframe_html.py](./scripts/validate_wireframe_html.py) 校验通过的离线可交互 `.html` 线框原型。
2. **下游衔接建议：** 评审确认后同步冻结 `ba-screen-ui-spec` 并推进 `ba-api-integration-spec`。
