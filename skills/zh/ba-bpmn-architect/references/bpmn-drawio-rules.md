# 参考规范：BPMN 2.0 建模与 Draw.io XML 结构规则

## 1. BPMN 2.0 核心建模红线
- **白盒池 vs. 黑盒池：** 内部组织/系统为白盒池（内含多条角色泳道 Swimlanes）；外部供应商/监管机构为扁平黑盒池。
- **顺序流（Sequence Flow）：** 实线实心箭头，仅用于同一白盒池内部（同泳道或跨泳道）。
- **消息流（Message Flow）：** 虚线空心圆起点+空心箭头（`dashed=1;startArrow=oval;startFill=0;endArrow=open;endFill=0;`），专用于跨池通信。
- **网关平衡与标签：** 每个 XOR 网关的出口边必须标明互斥条件（如 `通过` / `驳回`）。

## 2. Draw.io (`mxGraphModel`) XML 完整性要求
- 顶层结构：`<mxfile> → <diagram> → <mxGraphModel> → <root>`。
- 必须保留根单元格 `<mxCell id="0" />` 与 `<mxCell id="1" parent="0" />`。
- 所有连线（`edge="1"`）的 `source` 与 `target` 必须精确匹配已定义的节点 `id`，严禁悬空。
- 所有节点坐标（`x`, `y`, `width`, `height`）相对其 `parent` 容器计算，留出充足间距避免文字遮挡。
