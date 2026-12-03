---
name: ba-brd-writer
description: >-
  编写可追溯的企业级业务需求文档（BRD），贯通业务目标（OBJ-xx）、业务规则（BR-xx）、
  按渠道拆分的 MoSCoW 功能需求（FR-xx，Must 上限 <=70%，拆分客户端与运营后台）、
  全量量化非功能需求（NFR-xx）及安全与数据完整性红线。适用于"写 BRD"、"业务需求文档"、
  "功能清单"、"MoSCoW 优先级"、"write BRD"、"business requirements"。
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: \"1.1.0\"
  category: business-analysis
  sdlc_phase: phase-2-analysis
---

# 企业级业务需求文档（BRD）编写专家

## 定位与适用场景
将调研纪要、干系人范围说明或原始业务诉求转化为高度规范、双向可追溯的 **业务需求文档（BRD）**，将商业目标（`OBJ-xx`）严谨映射至业务规则（`BR-xx`）、功能需求（`FR-xx`）与可量化非功能需求（`NFR-xx`）。

### 配套资产包（5 组件结构）
- **BRD 标准模板：** [templates/brd-template.md](./templates/brd-template.md)
- **NFR 量化与 MoSCoW 指南：** [references/brd-nfr-moscow.md](./references/brd-nfr-moscow.md)
- **行业合规与安全红线清单：** [references/domain-guardrails.md](./references/domain-guardrails.md)
- **静态校验配置：** [assets/brd-moscow-nfr-config.json](./assets/brd-moscow-nfr-config.json)
- **确定性校验脚本：** [scripts/validate_brd.py](./scripts/validate_brd.py)

### 不适用场景（负向路由）
- **不要用于** 画面级字段校验表、API 报文字段或系统技术规格 → 请调用 `ba-srs-writer` 或 `ba-screen-ui-spec`。
- **不要用于** 编写冲刺就绪的敏捷用户故事（Given/When/Then）→ 请调用 `ba-user-story`。
- **不要用于** 整理未确认的会议原始记录 → 请先运行 `ba-meeting-minutes` 建立 `DEC-xx` 基线。
- **不要用于** 绘制 BPMN 2.0 `.drawio` 泳道图 → 请调用 `ba-bpmn-architect`。

## 执行工作流

1. **输入完备性门禁（Discovery Gate）：**
   - 检查是否已明确 **商业目标（`OBJ-xx`）**、**核心干系人** 以及 **范围内/范围外边界**。
   - 若缺失指标或政策阈值，仍按 [templates/brd-template.md](./templates/brd-template.md) 生成完整 BRD 骨架，并将未决内容标记 `[待确认]`——严禁杜撰 KPI 或 SLA。

2. **撰写 BRD 七大核心章节：**
   - 依序完成：执行摘要与 `OBJ-01..` → 范围界定（客户端 vs. 运营后台）→ 关键干系人 → **业务规则（`BR-01..`）** → **功能需求（`FR-01..`，含 MoSCoW）** → **非功能需求（`NFR-01..`，全量量化）** → 安全驳回记录、假设与待确认事项。

3. **严格区分 `BR`、`FR` 与 `NFR`：**
   - **`BR-xx`（业务规则）：** 不可违背的业务/合规约束（例如“未满 18 周岁不得开立 eKYC 账户”）。
   - **`FR-xx`（功能需求）：** 明确标注所属渠道（`App` vs. `Ops Portal`）与 **MoSCoW** 优先级（`Must / Should / Could / Won't`），严格控制 `Must <= 70%`。
   - **`NFR-xx`（非功能需求）：** 性能、并发、可用性、安全与数据完整性——必须带可测试指标，参照 [references/brd-nfr-moscow.md](./references/brd-nfr-moscow.md) 与 [references/babok-req-schema-prioritization.md](./references/babok-req-schema-prioritization.md)。

4. **行业安全与合规门禁：**
   - 对照 [references/domain-guardrails.md](./references/domain-guardrails.md) 主动排查违规诉求（例如“允许员工通过微信代收客户证件照再代传后台”、明文存储 PII、资金接口缺少幂等键），将其写入 **安全风险与驳回说明** 并给出合规替代方案，绝不盲目写入 `FR-xx`。

5. **确定性脚本校验闭环：**
   ```bash
   python3 ./scripts/validate_brd.py <path/to/brd.md>
   ```
   确保 `OBJ/BR/FR/NFR` 编号完整、MoSCoW `Must <= 70%`、无空泛 NFR 形容词，直至退出码为 `0`。

## Anti-Patterns 与业务红线
- **严禁撰写空泛 NFR：** 绝不能写“系统快速、易用、高安全”，必须量化（如 `p95 < 1.0s`、`1,000 CCU`、可用性 `>= 99.9%`、`RPO <= 15 min`、`RTO <= 2h`、`TLS 1.3` / `AES-256`、`Idempotency Key`）。
- **严禁超过 70% 的 FR 标为 `Must`：** 将非首期阻断功能合理下沉为 `Should` / `Could` / `Won't`，防止 MVP 膨胀。
- **严禁混排运营后台功能：** 审核流（核验→批准）、RBAC 权限与审计日志必须单列于 Ops Portal。
- **严禁省略可追溯编号：** 缺失 `OBJ/BR/FR/NFR` 将直接破坏下游 RTM 链路。

## 预期交付物
1. 通过 [scripts/validate_brd.py](./scripts/validate_brd.py) 校验的完整 BRD 文档。
2. 安全/合规驳回说明与待确认问题清单（`[待确认]`）。
3. **下游衔接建议：** 进入 `ba-gap-ooa`、`ba-bpmn-architect`、`ba-srs-writer` 或 `ba-usecase-spec`。
