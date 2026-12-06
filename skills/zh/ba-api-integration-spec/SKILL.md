---
name: ba-api-integration-spec
description: >-
  适用于"API 规格"、"接口文档"、"字段映射"、"时序图"、"OpenAPI
  契约"、"Webhook 规范"、"API spec"、"sequence
  diagram"。编写企业级 REST 与 Webhook API
  集成规格说明书（API-xx）、OpenAPI 3.1
  接口契约、源到目标字段映射表（空值/默认值与转换逻辑）、HTTP
  与业务错误码目录、系统韧性规范（Idempotency-Key
  幂等键、超时、指数退避重试、HMAC Webhook
  验签）以及经scripts/validate_sequence_puml.py 校验的
  PlantUML 时序图。
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: "1.1.0"
  category: technical-design
  sdlc_phase: phase-4-technical-design
---

# REST / Webhook API 集成规格与时序图专家

## 定位与适用场景
在系统详细设计阶段（Phase 4）交付前后端及外部合作伙伴可直接联调的 **接口契约包**：涵盖 REST API 规格说明（`API-xx`）、OpenAPI 3.1 YAML 契约、源到目标字段映射与转换逻辑、HTTP + 领域错误码目录、幂等超时韧性策略，以及严格平衡激活条与分支块的 **PlantUML 交互时序图**。

### 配套资产包（5 组件结构）
- **API 规格模板：** [templates/api-spec-template.md](./templates/api-spec-template.md)
- **OpenAPI 3.1 模板：** [templates/openapi-template.yaml](./templates/openapi-template.yaml)
- **时序图模板：** [templates/sequence-template.puml](./templates/sequence-template.puml)
- **字段映射与韧性规范：** [references/api-mapping-resilience-rules.md](./references/api-mapping-resilience-rules.md)
- **实战范例（eKYC OCR 接口）：** [references/worked-example-ekyc-ocr-api.md](./references/worked-example-ekyc-ocr-api.md)
- **标准 HTTP 错误码目录：** [assets/http-error-catalog.json](./assets/http-error-catalog.json)
- **确定性时序图校验脚本：** [scripts/validate_sequence_puml.py](./scripts/validate_sequence_puml.py)

### 不适用场景（负向路由）
- **不要用于** 业务泳道 BPMN 流程图 → 请调用 `ba-bpmn-architect`。
- **不要用于** 物理库表 ERD 设计 → 请调用 `ba-erd-data-model`。

## 执行工作流

1. **定义 API 契约与字段映射表（`API-01..`）：**
   - 基于 [templates/api-spec-template.md](./templates/api-spec-template.md) 与 [templates/openapi-template.yaml](./templates/openapi-template.yaml) 明确请求方法、路径、鉴权（Bearer JWT / mTLS）、`Idempotency-Key` 请求头、源/目标字段映射与空值处理规则。

2. **定义错误码目录与分布式韧性规则：**
   - 参照 [assets/http-error-catalog.json](./assets/http-error-catalog.json) 与 [references/api-mapping-resilience-rules.md](./references/api-mapping-resilience-rules.md) 明确 `400/401/403/409/422/429/502/504` 处理逻辑、超时时间、指数退避重试次数、Webhook HMAC-SHA256 验签与挂账待对账态（`PENDING_RECONCILIATION`）。参考 [references/worked-example-ekyc-ocr-api.md](./references/worked-example-ekyc-ocr-api.md)。

3. **绘制合规 PlantUML 时序图（`.puml`）：**
   - 基于 [templates/sequence-template.puml](./templates/sequence-template.puml) 描绘正常流、幂等命中（`opt`）、校验失败与外部超时兜底（`alt / else / end`），确保所有参与者预先声明且 `activate / deactivate`、`alt / end` 严格成对闭合。

4. **确定性脚本校验闭环：**
   ```bash
   python3 ./scripts/validate_sequence_puml.py <path/to/sequence.puml>
   ```
   确认无未声明参与者、无未闭合块、无不配对的激活条，退出码为 `0`。

## Anti-Patterns 与业务红线
- **严禁写操作 API 缺少 `Idempotency-Key` 幂等保护：** 网络抖动重发会导致重复扣款或重复开户。
- **严禁把外部超时误判为确定失败：** 超时必须落盘为 `PENDING_RECONCILIATION` 等待异步查询或日终对账，不可直接退款重发。
- **严禁 Webhook 回调不做 HMAC 签名与时间戳防重放校验。**
- **严禁时序图遗漏 `deactivate` 或 `end` 导致渲染崩溃。**

## 预期交付物
1. 完整 API 集成规格 `.md`、OpenAPI `.yaml` 契约，以及经 [scripts/validate_sequence_puml.py](./scripts/validate_sequence_puml.py) 验证通过的 `.puml` 时序图。
2. **下游衔接建议：** 进入 `ba-sql-analytics-report` 设计对账 SQL，或进入 `ba-uat-test-suite` 编写接口异常验收用例。
