# 实战范例：`API-01` — 移动端 eKYC 提交与外部 OCR 核验契约

- **端点：** `POST /api/v1/ekyc/applications`（鉴权：Bearer JWT，强制头：`Idempotency-Key`）
- **超时与降级：** 调用外部 OCR 供应商限时 `3s`；超时或 5xx 触发指数退避重试 2 次；仍超时则返回 `202 Accepted (PENDING_RECONCILIATION)` 交由后台异步补偿。
- **领域错误码：** `422 ERR_UNDERAGE_BR01`（年龄未满 18 岁）、`409 ERR_DUPLICATE_ID`（证件号已存在有效申请）。
