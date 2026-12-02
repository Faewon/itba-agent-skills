# 実例：デジタル銀行 eKYC 論理 ERD・データ辞書

- `customer`（`phone_enc <<PII-AES256>>`、`phone_hash <<UK>>`、`deleted_at` 論理削除）`1:N` → `account`（`available_balance DECIMAL(19,4)`）`1:N` → 追記専用 `transaction_ledger`（`idempotency_key <<UK>>`、`amount DECIMAL(19,4)`）。
