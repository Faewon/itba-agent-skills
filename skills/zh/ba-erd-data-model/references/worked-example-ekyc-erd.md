# 实战范例：数字银行 eKYC 逻辑 ERD 与关键数据字典

- **核心表设计：** `customer`（`phone_enc <<PII-AES256>>` + `phone_hash <<UK>>` + `deleted_at` 逻辑删除）`1:N` 关联 `account`（`available_balance DECIMAL(19,4)`），`account` `1:N` 关联仅追加的 `transaction_ledger`（`idempotency_key <<UK>>`, `amount DECIMAL(19,4)`）。
- **防重约束：** `transaction_ledger.idempotency_key` 建立全局唯一索引 `<<UK>>`，从数据库层兜底幂等性。
