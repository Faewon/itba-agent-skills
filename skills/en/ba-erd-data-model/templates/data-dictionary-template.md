# ENTERPRISE DATA DICTIONARY & STORAGE SPECIFICATION

- **Project / Module:** `<Project Name>`
- **Version:** `v1.0 (Draft)`
- **Author (BA):** `<BA Name>`
- **Companion ERD File:** `erd.puml`

---

## 1. Entity Inventory & Mutability Policy

| Entity (`Table Name`) | Domain Purpose | Mutability / Deletion Policy | Retention Policy |
| :--- | :--- | :--- | :--- |
| `customer` | Retail/Corporate party master | Mutable + Soft Delete (`deleted_at`) | `10 years` after closure (`[TO BE CONFIRMED]`) |
| `account` | Financial account state & balances | Mutable with Optimistic Lock (`version`) | `10 years` after closure |
| `transaction_ledger` | Double-entry financial ledger | **Immutable Append-Only** (reversal entries only) | `10 years` WORM / Archive |

---

## 2. Column-Level Data Dictionary

| Table | Column | SQL Type | Key / Index | Null? | Default | PII / Security Class | Allowed Values / FK / Business Rule (`BR-xx`) |
| :--- | :--- | :--- | :---: | :---: | :--- | :---: | :--- |
| `customer` | `customer_id` | `UUID` | `PK` | No | `uuidv7()` | Internal | Surrogate primary key. |
| `customer` | `phone_enc` | `VARCHAR(256)` | — | No | — | `PII-SENSITIVE` (`AES-256`) | Encrypted E.164 phone number (`NFR-06`). |
| `customer` | `phone_hash` | `CHAR(64)` | `UK` | No | — | `PII-HASH` (`HMAC-SHA256`) | Blind index for duplicate phone check (`BR-01`). |
| `account` | `account_id` | `UUID` | `PK` | No | `uuidv7()` | Internal | Surrogate primary key. |
| `account` | `customer_id` | `UUID` | `FK, IDX` | No | — | Internal | References `customer(customer_id)`. |
| `account` | `currency_code` | `CHAR(3)` | `IDX` | No | `'VND'` | Financial | ISO-4217 currency code. |
| `account` | `available_balance` | `DECIMAL(19,4)` | — | No | `0.0000` | Financial | Must satisfy `>= 0.0000` unless overdraft enabled (`[TO BE CONFIRMED]`). |
| `transaction_ledger` | `entry_id` | `UUID` | `PK` | No | `uuidv7()` | Internal | Immutable ledger entry ID. |
| `transaction_ledger` | `idempotency_key` | `VARCHAR(64)` | `UK` | No | — | Internal | Deduplicates retried API postings (`NFR-04`). |
| `transaction_ledger` | `amount` | `DECIMAL(19,4)` | — | No | — | Financial | Strictly `> 0.0000` (`DECIMAL`, never `FLOAT`). |

---

## 3. Composite Indexes & Partitioning Notes
- `idx_ledger_account_occurred`: `(account_id, occurred_at DESC)` — supports paginated statement inquiry (`< 1.0s` p95).
- **Open Schema Questions:**
  - `OQ-01`: `[TO BE CONFIRMED]` Confirm partition granularity (`MONTHLY` vs. `QUARTERLY`) on `transaction_ledger`.
