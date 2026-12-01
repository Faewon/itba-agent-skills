# Worked Example: Digital Wallet & Multi-Role Account ERD + Data Dictionary

## 1. Validated PlantUML Crow's Foot ERD

```plantuml
@startuml
title Logical ERD — Digital Wallet & Multi-Role Account Ledger (3NF)
hide circle
skinparam linetype ortho

entity "customer" as customer {
  * customer_id : UUID <<PK>>
  --
  * phone_enc : VARCHAR(256) <<PII-AES256>>
  * phone_hash : CHAR(64) <<UK>>
  * full_name : VARCHAR(150)
  * kyc_tier : VARCHAR(16)
  * created_at : TIMESTAMPTZ
  * updated_at : TIMESTAMPTZ
  deleted_at : TIMESTAMPTZ
}

entity "wallet_account" as wallet_account {
  * wallet_id : UUID <<PK>>
  --
  * account_no : VARCHAR(20) <<UK>>
  * currency_code : CHAR(3)
  * ledger_balance : DECIMAL(19,4)
  * hold_amount : DECIMAL(19,4)
  * status : VARCHAR(16)
  * version : INT
  * created_at : TIMESTAMPTZ
  * updated_at : TIMESTAMPTZ
}

entity "wallet_member" as wallet_member {
  * wallet_member_id : UUID <<PK>>
  --
  * customer_id : UUID <<FK>>
  * wallet_id : UUID <<FK>>
  * member_role : VARCHAR(16)
  * per_txn_limit_amount : DECIMAL(19,4)
  * granted_at : TIMESTAMPTZ
  revoked_at : TIMESTAMPTZ
}

entity "ledger_entry" as ledger_entry {
  * entry_id : UUID <<PK>>
  --
  * wallet_id : UUID <<FK>>
  * idempotency_key : VARCHAR(64) <<UK>>
  * entry_direction : VARCHAR(6)
  * amount : DECIMAL(19,4)
  * running_balance : DECIMAL(19,4)
  * reference_txn_id : UUID
  * posted_at : TIMESTAMPTZ
}

customer ||--o{ wallet_member : holds
wallet_account ||--|{ wallet_member : grants_access
wallet_account ||--o{ ledger_entry : records
@enduml
```

> **Why `wallet_member` exists:** A retail customer can co-manage multiple family/business wallets, and one shared wallet can have multiple authorized members (`OWNER`, `SPENDER`, `VIEWER`). `wallet_member` cleanly decomposes the `M:N` relationship into two `1:N` foreign keys while storing role-specific `per_txn_limit_amount`.

---

## 2. Excerpted Enterprise Data Dictionary (`wallet_account` & `ledger_entry`)

| Table | Column | SQL Type | Key / Index | Null? | Default | PII / Security | Business Rule & Mutability |
| :--- | :--- | :--- | :---: | :---: | :--- | :---: | :--- |
| `wallet_account` | `wallet_id` | `UUID` | `PK` | No | `uuidv7()` | Internal | Surrogate primary key. |
| `wallet_account` | `currency_code` | `CHAR(3)` | `IDX` | No | `'VND'` | Internal | ISO-4217 code (`VND`, `USD`). |
| `wallet_account` | `ledger_balance` | `DECIMAL(19,4)` | — | No | `0.0000` | Financial | Settled balance; `available = ledger_balance - hold_amount >= 0` (`BR-04`). |
| `wallet_account` | `version` | `INT` | — | No | `1` | Internal | Optimistic lock incremented on atomic balance update (`NFR-05`). |
| `ledger_entry` | `entry_id` | `UUID` | `PK` | No | `uuidv7()` | Internal | **Append-only immutable row** (no `UPDATE`/`DELETE` allowed). |
| `ledger_entry` | `idempotency_key` | `VARCHAR(64)` | `UK` | No | — | Internal | Deduplicates retried debit/credit calls (`NFR-04`). |
| `ledger_entry` | `entry_direction` | `VARCHAR(6)` | — | No | — | Financial | Enum `'DEBIT'` or `'CREDIT'`. |
| `ledger_entry` | `amount` | `DECIMAL(19,4)` | — | No | — | Financial | Strictly `> 0.0000`; reversals insert an opposite-direction `ledger_entry`. |
