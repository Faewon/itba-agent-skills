# エンタープライズ・データ辞書（Data Dictionary）

- **プロジェクト名：** `<プロジェクト名>`
- **参照 ERD：** `templates/erd-template.puml`

## 1. テーブル `customer`（顧客マスタ — 論理削除）

| カラム名 | データ型 | 制約 | PII / 暗号化 | 業務定義・値域 |
| :--- | :--- | :---: | :--- | :--- |
| `customer_id` | `UUID` | `PK` | 対象外 | 顧客一意識別子 |
| `phone_enc` | `VARCHAR(256)` | `NOT NULL` | `AES-256` 暗号化 | 暗号化済み電話番号 |
| `phone_hash` | `CHAR(64)` | `UK, NOT NULL` | `SHA-256` ハッシュ | 一意性検証・完全一致検索用 |
| `status` | `VARCHAR(20)` | `NOT NULL` | 対象外 | `ACTIVE`, `FROZEN`, `CLOSED` |
| `deleted_at` | `TIMESTAMPTZ` | `NULL` | 対象外 | 論理削除タイムスタンプ |

## 2. テーブル `transaction_ledger`（取引元帳 — 追記専用 WORM）

| カラム名 | データ型 | 制約 | PII / 暗号化 | 業務定義・値域 |
| :--- | :--- | :---: | :--- | :--- |
| `entry_id` | `UUID` | `PK` | 対象外 | 仕訳明細主キー |
| `account_id` | `UUID` | `FK` | 対象外 | `account.account_id` 外部キー |
| `idempotency_key` | `VARCHAR(64)` | `UK, NOT NULL` | 対象外 | 冪等重複防止キー（24時間以上保持） |
| `amount` | `DECIMAL(19,4)` | `NOT NULL` | 対象外 | 固定小数点取引金額（浮動小数点禁止） |
