# Quy chuẩn Thiết kế ERD Chân chim (Crow's Foot 3NF) & Từ điển Dữ liệu

## 1. Bảng Ký hiệu Bội số Quan hệ Crow's Foot trong PlantUML

Mọi đường liên kết trên ERD bắt buộc thể hiện đủ **bội số tối thiểu** (`0` tùy chọn vs. `1` bắt buộc) và **bội số tối đa** (`1` vs. `nhiều`):

| Cú pháp PlantUML | Ý nghĩa (Trái sang Phải) | Ví dụ Nghiệp vụ |
| :---: | :--- | :--- |
| `A \|\|--\|\| B` | Đúng `1 A` gắn với đúng `1 B` | `onboarding_application \|\|--\|\| kyc_scorecard` |
| `A \|\|--o\| B` | `1 A` gắn với `0 hoặc 1 B` | `onboarding_application \|\|--o\| payment_account` (chỉ sinh tài khoản khi duyệt đạt) |
| `A \|\|--o{ B` | `1 A` gắn với `0 hoặc nhiều B` | `customer \|\|--o{ payment_account` |
| `A \|\|--\|{ B` | `1 A` gắn với `1 hoặc nhiều B` | `order \|\|--\|{ order_item` (đơn hàng không thể có 0 dòng hàng) |
| `A }o--o{ B` *(CẤM)* | Quan hệ `N-N` chưa phân rã | Bắt buộc tách bảng trung gian `A \|\|--o{ A_B_link` và `B \|\|--o{ A_B_link` |

---

## 2. Danh sách Kiểm tra Chuẩn hóa 3NF & Cột Hệ thống

1. **Chuẩn 1NF (Nguyên tử):** Không lưu danh sách phân cách bằng dấu phẩy (`"MAKER,CHECKER"`) trong 1 cột `VARCHAR` — phải tách bảng con/bảng trung gian (ngoại trừ cột `JSONB` lưu bản chụp bất biến trong `audit_log`).
2. **Chuẩn 2NF (Phụ thuộc đầy đủ vào khóa):** Trên bảng trung gian (`order_vouchers`), các thuộc tính (`discount_amount`) phải phụ thuộc vào trọn bộ cặp khóa `(order_id, voucher_id)`.
3. **Chuẩn 3NF (Không phụ thuộc bắc cầu):** Không lưu lặp `branch_name` bên trong bảng `payment_accounts` khi đã có `branch_id` (ngoại lệ có chủ đích: cột chụp giá tại thời điểm mua `snapshot_unit_price` trong `order_items` để đổi giá danh mục sau này không làm sai lệch hóa đơn cũ).
4. **Bộ cột Audit & Kiểm soát Đồng thời (Concurrency):**
   - Bảng danh mục/trạng thái có cập nhật: `created_at TIMESTAMPTZ NOT NULL`, `updated_at TIMESTAMPTZ NOT NULL`, `version INT NOT NULL DEFAULT 1` (khóa lạc quan chống ghi đè), `deleted_at TIMESTAMPTZ NULL`.
   - Bảng sổ cái bút toán (`ledger_entry`) & `audit_log`: Chỉ có `occurred_at` / `posted_at TIMESTAMPTZ NOT NULL` (**không** có `updated_at`, **không** có `deleted_at`).

---

## 3. Phân lớp Bảo mật Trường PII & Quy tắc Đánh Chỉ mục

| Phân lớp | Ví dụ Trường dữ liệu | Yêu cầu Lưu trữ & Truy vấn |
| :--- | :--- | :--- |
| **`PII-CRITICAL`** | Số CCCD/Hộ chiếu, Số thẻ PAN, Mã số thuế | Mã hóa `AES-256-GCM` + tách cột băm `HMAC-SHA256` (`national_id_hash`) nếu cần chặn trùng/tìm kiếm chính xác; che `********1234` trên UI. |
| **`PII-SENSITIVE`** | Số điện thoại, Email, Ngày sinh, Địa chỉ | Mã hóa khi lưu trữ; cấm ghi rõ (plaintext) ra application log. |
| **`FINANCIAL`** | Số dư, Số tiền giao dịch, Phí, Hạn mức | `DECIMAL(19,4)` + `currency_code CHAR(3)` + ràng buộc `CHECK (amount >= 0)` nếu nghiệp vụ không âm. |
| **`INTERNAL`** | Mã trạng thái, Mã sản phẩm, Dấu thời gian | Đánh composite B-Tree index khớp bộ lọc tra cứu trên `Ops Portal` và job đối soát `T+1`. |
