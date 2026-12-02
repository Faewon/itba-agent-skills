# 企业级数据字典（Data Dictionary）

- **项目名称：** `<项目名称>`
- **关联 ERD：** `templates/erd-template.puml`

## 1. 表 `customer`（客户主档表 — 逻辑删除）

| 字段名 | 数据类型 | 约束 | PII / 加密策略 | 业务含义与枚举值 |
| :--- | :--- | :---: | :--- | :--- |
| `customer_id` | `UUID` | `PK` | 否 | 客户全局唯一标识 |
| `phone_enc` | `VARCHAR(256)` | `NOT NULL` | `AES-256` 密文 | 加密存储的客户手机号 |
| `phone_hash` | `CHAR(64)` | `UK, NOT NULL` | `SHA-256` 哈希 | 用于唯一校验与精确检索 |
| `status` | `VARCHAR(20)` | `NOT NULL` | 否 | `ACTIVE`, `FROZEN`, `CLOSED` |
| `deleted_at` | `TIMESTAMPTZ` | `NULL` | 否 | 逻辑删除时间（Soft Delete） |

## 2. 表 `transaction_ledger`（交易账本表 — 仅追加 WORM）

| 字段名 | 数据类型 | 约束 | PII / 加密策略 | 业务含义与枚举值 |
| :--- | :--- | :---: | :--- | :--- |
| `entry_id` | `UUID` | `PK` | 否 | 账务分录主键 |
| `account_id` | `UUID` | `FK` | 否 | 关联 `account.account_id` |
| `idempotency_key` | `VARCHAR(64)` | `UK, NOT NULL` | 否 | 幂等防重键（24h+ 唯一约束） |
| `amount` | `DECIMAL(19,4)` | `NOT NULL` | 否 | 精确交易金额（严禁浮点） |
