# TỪ ĐIỂN DỮ LIỆU & ĐẶC TẢ LƯU TRỮ (ENTERPRISE DATA DICTIONARY)

- **Dự án / Phân hệ:** `<Tên dự án>`
- **Phiên bản:** `v1.0 (Bản nháp)`
- **Tác giả (BA):** `<Tên BA>`
- **File ERD đi kèm:** `erd.puml`

---

## 1. Danh mục Thực thể & Chính sách Xóa / Bất biến

| Tên bảng (`Entity`) | Ý nghĩa Nghiệp vụ | Chính sách Cập nhật / Xóa | Thời hạn Lưu trữ |
| :--- | :--- | :--- | :--- |
| `customer` | Hồ sơ gốc Khách hàng | Cho phép cập nhật + Xóa mềm (`deleted_at`) | `10 năm` sau khi đóng (`[CẦN XÁC NHẬN]`) |
| `account` | Tài khoản & Số dư hiện hành | Cập nhật kèm khóa lạc quan (`version`) | `10 năm` sau khi đóng |
| `transaction_ledger` | Sổ cái bút toán giao dịch | **Bất biến Append-Only** (chỉ thêm bút toán đảo) | `10 năm` WORM / Lưu trữ lạnh |

---

## 2. Đặc tả Chi tiết Từng Cột (Column-Level Dictionary)

| Tên bảng | Tên cột | Kiểu SQL | Khóa / Index | Null? | Mặc định | Phân lớp Bảo mật | Miền giá trị / Khóa ngoại / Luật (`BR-xx`) |
| :--- | :--- | :--- | :---: | :---: | :--- | :---: | :--- |
| `customer` | `customer_id` | `UUID` | `PK` | Không | `uuidv7()` | Nội bộ | Khóa chính tự sinh. |
| `customer` | `phone_enc` | `VARCHAR(256)` | — | Không | — | `PII-SENSITIVE` (`AES-256`) | SĐT định dạng E.164 đã mã hóa (`NFR-06`). |
| `customer` | `phone_hash` | `CHAR(64)` | `UK` | Không | — | `PII-HASH` (`HMAC-SHA256`) | Mã băm phục vụ kiểm tra trùng SĐT (`BR-01`). |
| `account` | `account_id` | `UUID` | `PK` | Không | `uuidv7()` | Nội bộ | Khóa chính tự sinh. |
| `account` | `customer_id` | `UUID` | `FK, IDX` | Không | — | Nội bộ | Tham chiếu `customer(customer_id)`. |
| `account` | `currency_code` | `CHAR(3)` | `IDX` | Không | `'VND'` | Tài chính | Mã tiền tệ chuẩn ISO-4217. |
| `account` | `available_balance` | `DECIMAL(19,4)` | — | Không | `0.0000` | Tài chính | Ràng buộc `>= 0.0000` trừ khi có hạn mức thấu chi (`[CẦN XÁC NHẬN]`). |
| `transaction_ledger` | `entry_id` | `UUID` | `PK` | Không | `uuidv7()` | Nội bộ | Định danh bút toán bất biến. |
| `transaction_ledger` | `idempotency_key` | `VARCHAR(64)` | `UK` | Không | — | Nội bộ | Khóa chống ghi trùng giao dịch (`NFR-04`). |
| `transaction_ledger` | `amount` | `DECIMAL(19,4)` | — | Không | — | Tài chính | Bắt buộc `> 0.0000` (`DECIMAL`, cấm dùng `FLOAT`). |

---

## 3. Chỉ mục Tổ hợp & Ghi chú Phân vùng
- `idx_ledger_account_occurred`: `(account_id, occurred_at DESC)` — tối ưu truy vấn sao kê phân trang (`< 1.0s` p95).
- **Câu hỏi mở:**
  - `OQ-01`: `[CẦN XÁC NHẬN]` Chốt chu kỳ phân vùng bảng `transaction_ledger` (`THEO THÁNG` hay `THEO QUÝ`).
