# REST API 集成规格说明书（`API-01`）

- **接口编号：** `API-01`
- **接口路径：** `POST /api/v1/transactions`
- **鉴权方式：** Bearer JWT + 必填请求头 `Idempotency-Key`
- **溯源需求：** `FR-01`, `SYS-01`, `SCR-01`

## 1. 源到目标字段映射表（Field Mapping）

| 源字段（请求 JSON） | 目标字段（核心/DB） | 类型 | 必填 | 转换与空值处理规则 |
| :--- | :--- | :---: | :-: | :--- |
| `header.Idempotency-Key` | `transaction_ledger.idempotency_key` | `UUID` | 是 | 去空格校验 UUIDv4，24h 唯一幂等缓存 |
| `body.account_id` | `transaction_ledger.account_id` | `UUID` | 是 | 校验账户存在且状态为 `ACTIVE` |
| `body.amount` | `transaction_ledger.amount` | `STRING -> DECIMAL(19,4)` | 是 | 严禁浮点传输，使用字符串转 `DECIMAL(19,4)` |

## 2. HTTP 与业务错误码目录

| HTTP 状态码 | 业务错误码 | 触发场景 | 客户端/调用方处理策略 |
| :-: | :--- | :--- | :--- |
| `201` | `SUCCESS` | 业务执行与落账成功 | 展示回执页 |
| `202` | `PENDING_RECONCILIATION` | 外部合作方超时或 5xx | 展示“处理中”提示并等待回调/轮询 |
| `422` | `ERR_UNDERAGE_BR01` | 不满足业务合规规则 | 停留表单页并展示行内错误提示 |

## 3. 韧性与安全配置
- **超时：** 外部调用连接超时 `2s`、读超时 `8s`；重试仅限幂等查询或携带相同 `Idempotency-Key` 的写请求（最多 2 次指数退避）。
- **Webhook 验签：** 强制校验 `X-Signature`（HMAC-SHA256）与 5 分钟时间戳窗口。
