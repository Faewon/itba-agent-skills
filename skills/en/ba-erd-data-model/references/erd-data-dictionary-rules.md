# Logical ERD (Crow's Foot 3NF) & Enterprise Data Dictionary Rules

## 1. PlantUML Crow's Foot Cardinality Reference

Always express both **minimum** (`0` optional vs. `1` mandatory) and **maximum** (`1` vs. `many`) multiplicity on every relationship:

| Crow's Foot Syntax | Left-to-Right Meaning | Example Domain Rule |
| :---: | :--- | :--- |
| `A \|\|--\|\| B` | Exactly one `A` to exactly one `B` | `onboarding_application \|\|--\|\| kyc_scorecard` |
| `A \|\|--o\| B` | One `A` to zero-or-one `B` | `onboarding_application \|\|--o\| payment_account` (created only upon approval) |
| `A \|\|--o{ B` | One `A` to zero-or-many `B` | `customer \|\|--o{ payment_account` |
| `A \|\|--\|{ B` | One `A` to one-or-many `B` | `order \|\|--\|{ order_item` (an order cannot exist with 0 items) |
| `A }o--o{ B` *(FORBIDDEN)* | Unresolved `M:N` | Decompose into `A \|\|--o{ A_B_link` and `B \|\|--o{ A_B_link` |

---

## 2. Third-Normal-Form (3NF) & Enterprise Schema Checklist

1. **1NF (Atomicity):** Never store comma-separated IDs (`"ROLE_MAKER,ROLE_CHECKER"`) in a `VARCHAR` column—normalize into a child/junction table (or explicitly justified `JSONB` solely for immutable audit snapshots).
2. **2NF (Full Key Dependency):** In composite-key or junction tables (`order_vouchers`), non-key attributes (`applied_discount_amount`) must depend on the whole pair `(order_id, voucher_id)`.
3. **3NF (No Transitive Dependency):** Do not store mutable `branch_name` inside `payment_accounts` alongside `branch_id`—join to `branches` (exception: historical point-in-time snapshot columns explicitly named `snapshot_item_unit_price` on `order_items` so future catalog price edits never alter past invoices!).
4. **Standard Audit & Concurrency Columns:**
   - Mutable master tables: `created_at TIMESTAMPTZ NOT NULL`, `updated_at TIMESTAMPTZ NOT NULL`, `version INT NOT NULL DEFAULT 1` (optimistic locking), `deleted_at TIMESTAMPTZ NULL`.
   - Immutable ledger / audit tables: `created_at` / `occurred_at TIMESTAMPTZ NOT NULL` only (`NO updated_at`, `NO deleted_at`).

---

## 3. PII Security & Indexing Tier Classification

| Classification | Examples | Storage & Query Requirement |
| :--- | :--- | :--- |
| **`PII-CRITICAL`** | National ID / Passport, Card PAN, Tax ID | `AES-256-GCM` encrypted ciphertext + `HMAC-SHA256` hash column (`national_id_hash`) if uniqueness/search is needed; masked in UI (`********1234`). |
| **`PII-SENSITIVE`** | Phone number, Email, Full DOB, Home Address | Encrypted at rest (column or TDE + strict column RBAC); never written in plaintext logs. |
| **`FINANCIAL`** | Balance, Amount, Fee, Interest Rate, Limit | `DECIMAL(19,4)` + `currency_code CHAR(3)` + `CHECK (amount >= 0)` where negative values are illegal. |
| **`PUBLIC / INTERNAL`** | Status enums, Product codes, Timestamps | Standard B-Tree composite indexes matching `Ops Portal` search & `T+1` reconciliation filters. |
