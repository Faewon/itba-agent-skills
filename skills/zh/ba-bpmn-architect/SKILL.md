---
name: ba-bpmn-architect
description: >-
  设计符合 BPMN 2.0 规范的跨部门业务流程图（白盒池 vs. 黑盒池、泳道 Swimlane、
  实线顺序流 vs. 虚线消息流、原子事务与成对平衡网关），并导出可编辑的 Draw.io
  （.drawio mxGraphModel XML）文件，经 ./scripts/validate_drawio_xml.py 确定性校验。
  适用于"画 BPMN 2.0"、"泳道流程图"、"业务流程图"、"drawio XML"、"BPMN 2.0"、
  "swimlane"、"process flow"。
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: \"1.1.0\"
  category: process-modeling
  sdlc_phase: phase-2-analysis
---

# BPMN 2.0 业务流程架构师（Draw.io XML 导出）

## 定位与适用场景
将复杂的跨系统、跨角色业务流转化为符合 OMG BPMN 2.0 规范的 **泳道流程图**，并直接生成可在 Draw.io / diagrams.net 中无损打开编辑的 `.drawio` XML 文件。严格区分内部系统白盒池（White-Box Pool）与外部机构黑盒池（Black-Box Pool），杜绝顺序流跨池乱连。

### 配套资产包（5 组件结构）
- **BPMN `.drawio` 起始模板：** [templates/bpmn-starter.drawio](./templates/bpmn-starter.drawio)
- **BPMN 2.0 与 Draw.io XML 规范：** [references/bpmn-drawio-rules.md](./references/bpmn-drawio-rules.md)
- **静态样式配置：** [assets/drawio-bpmn-styles.json](./assets/drawio-bpmn-styles.json)
- **确定性 XML 校验脚本：** [scripts/validate_drawio_xml.py](./scripts/validate_drawio_xml.py)

### 不适用场景（负向路由）
- **不要用于** 实体状态生命周期机图 → 请调用 `ba-uml-state-activity`。
- **不要用于** 微服务与外部网关接口交互时序图 → 请调用 `ba-api-integration-spec`。

## 执行工作流

1. **划分池（Pools）与泳道（Swimlanes）：**
   - **白盒池（White-Box Pool）：** 我方可控系统/组织，内部按角色拆分泳道（如客户端 App、运营后台 Ops、核心规则引擎）。
   - **黑盒池（Black-Box Pool）：** 外部机构或第三方供应商（如 OCR 厂商、支付清算行），不展开其内部细节。

2. **设计流向与网关（严格遵循 BPMN 2.0 语义）：**
   - 同一池内（含跨泳道）使用 **实线顺序流（Sequence Flow）**。
   - 跨池通信（白盒池 ↔ 黑盒池）必须且只能使用 **虚线消息流（Message Flow）**。
   - 每个 XOR/AND 分支网关必须给所有出口边标注明确判断条件（如 `是`/`否`、`通过`/`驳回`），所有路径必须汇合或终止于明确的结束事件（End Event）。

3. **生成合规 Draw.io XML：**
   - 基于 [templates/bpmn-starter.drawio](./templates/bpmn-starter.drawio) 与 [assets/drawio-bpmn-styles.json](./assets/drawio-bpmn-styles.json) 输出扁平 `<root>` 结构，确保每个节点与连线 `id` 唯一且所有 `source`/`target` 均指向真实存在的 `mxCell`。
   - 详细规则见 [references/bpmn-drawio-rules.md](./references/bpmn-drawio-rules.md)。

4. **确定性 XML 校验闭环：**
   ```bash
   python3 ./scripts/validate_drawio_xml.py <path/to/process.drawio>
   ```
   验证 XML 解析、无悬空边、无重复 ID、跨池消息流合规，直至退出码为 `0`。

## Anti-Patterns 与业务红线
- **严禁跨池拉实线顺序流：** 外部第三方系统属于独立黑盒池，跨池通信必须使用虚线消息流（`dashed=1`）。
- **严禁画出没有终点的死胡同节点：** 除结束事件外，每个任务节点必须有出口流。
- **严禁网关分支不标注条件：** XOR 菱形网关出来的每条路径必须标明清晰互斥条件。
- **严禁 XML 中出现未转义字符或重复 `mxCell id`：** 文本中的 `&` 必须转义为 `&amp;`，否则 Draw.io 无法打开。

## 预期交付物
1. 经 [scripts/validate_drawio_xml.py](./scripts/validate_drawio_xml.py) 校验通过的 `.drawio` BPMN 2.0 文件。
2. **下游衔接建议：** 基于已定稿的业务泳道图进入 `ba-brd-writer` 或 `ba-usecase-spec`。
