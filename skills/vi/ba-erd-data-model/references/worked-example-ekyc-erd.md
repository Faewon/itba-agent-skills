# Ví dụ Thực tế: ERD & Từ điển Dữ liệu Ví điện tử Đa Thành viên (3NF)

## 1. Sơ đồ PlantUML Crow's Foot ERD Đã Kiểm định

```plantuml
@startuml
title Logical ERD — Ví điện tử & Sổ cái Đa Thành viên (Chuẩn 3NF)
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

customer ||--o{ wallet_member : tham_gia
wallet_account ||--|{ wallet_member : phan_quyen
wallet_account ||--o{ ledger_entry : hach_toan
@enduml
```

> **Lý do tách bảng trung gian `wallet_member`:** Một khách hàng có thể tham gia nhiều ví gia đình/nhóm, và một ví chung có nhiều thành viên (`OWNER`, `SPENDER`, `VIEWER`) với hạn mức chi tiêu `per_txn_limit_amount` riêng biệt.

---

## 2. Trích xuất Từ điển Dữ liệu (`wallet_account` & `ledger_entry`)

| Tên bảng | Tên cột | Kiểu SQL | Khóa / Index | Null? | Mặc định | Phân lớp Bảo mật | Luật nghiệp vụ & Tính bất biến |
| :--- | :--- | :--- | :---: | :---: | :--- | :---: | :--- |
| `wallet_account` | `wallet_id` | `UUID` | `PK` | Không | `uuidv7()` | Nội bộ | Khóa chính tự sinh. |
| `wallet_account` | `currency_code` | `CHAR(3)` | `IDX` | Không | `'VND'` | Tài chính | Mã tiền tệ chuẩn ISO-4217. |
| `wallet_account` | `ledger_balance` | `DECIMAL(19,4)` | — | Không | `0.0000` | Tài chính | Số dư sổ cái; `khả dụng = ledger_balance - hold_amount >= 0` (`BR-04`). |
| `wallet_account` | `version` | `INT` | — | Không | `1` | Nội bộ | Khóa lạc quan tăng +1 mỗi lần cập nhật số dư (`NFR-05`). |
| `ledger_entry` | `entry_id` | `UUID` | `PK` | Không | `uuidv7()` | Nội bộ | **Bút toán bất biến (Append-only)** — cấm sửa/xóa. |
| `ledger_entry` | `idempotency_key` | `VARCHAR(64)` | `UK` | Không | — | Nội bộ | Chống hạch toán trùng khi gọi lại API (`NFR-04`). |
| `ledger_entry` | `amount` | `DECIMAL(19,4)` | — | Không | — | Tài chính | Bắt buộc `> 0.0000`; hoàn tiền sinh dòng bút toán đảo chiều. |
