# Quy tắc Đặc tả Ánh xạ Dữ liệu (DMS), Đối soát Sai số 0.00 & Quản trị Cutover Go-Live

## 1. Lựa chọn Chiến lược Chuyển đổi & Cutover

| Chiến lược | Cơ chế vận hành | Bài toán phù hợp | Rào chắn bắt buộc cho BA |
| :--- | :--- | :--- | :--- |
| **Big-Bang Cutover (Khung bảo trì đêm/cuối tuần)** | Đóng băng ghi trên hệ thống cũ trong `2–6 giờ`, chạy ETL toàn phần/delta, đối soát `100%`, chuyển luồng sang hệ thống mới. | Sổ cái Core Banking, tài khoản thanh toán CASA, phân hệ kế toán ERP đòi hỏi toàn vẹn số dư tức thì. | Nạp trước dữ liệu lịch sử tĩnh từ `T-7 ngày` để đêm Go-Live chỉ nạp phần biến động 7 ngày + số dư chốt. |
| **Cuốn chiếu theo Tập khách hàng / Chi nhánh (Phased Wave)** | Chuyển đổi thí điểm (`Nhân viên nội bộ` → `1 Chi nhánh` → `10% Khách lẻ` → `100%`) qua nhiều đợt. | SaaS đa tenant, nâng cấp thẻ/ví có ranh giới phân nhóm rõ ràng. | Đặc tả rõ luồng định tuyến liên thông khi Khách hàng đã chuyển đổi giao dịch với Khách hàng chưa chuyển đổi. |
| **Chạy song song / Đối chiếu bóng (Parallel / Shadow Run)** | Hệ thống cũ vẫn là nguồn gốc (SoR), đồng bộ CDC sang hệ thống mới để so khớp kết quả hàng ngày trước khi cắt hẳn. | Hệ thống bù trừ thanh toán, chấm điểm rủi ro tín dụng, báo cáo pháp lý NHNN. | Quy định cảnh báo lệch tự động mỗi ngày và hệ thống nào làm chuẩn khi phát sinh chênh lệch. |

---

## 2. Quy chuẩn Bảng Ánh xạ Dữ liệu Nguồn–Đích (DMS — `MAP-xx`)

1. **Kiểm tra Kiểu dữ liệu, Độ dài byte & Bảng mã tiếng Việt:** Chuỗi `VARCHAR(50)` mã TCVN3/VNI khi chuyển sang UTF-8 có thể phình số byte hoặc lỗi dấu — bắt buộc chuẩn hóa `UTF-8 NFC` và `TRIM()`.
2. **Ánh xạ Đầy đủ Mọi Giá trị Enum Thực tế trong Production:** Phải chạy `SELECT DISTINCT status FROM legacy_table` trên dữ liệu thật trước khi viết DMS (tránh bỏ sót các mã lịch sử như `'9'`, `'X'`, rỗng `''` không có trong tài liệu cũ).
3. **Quy tắc Xử lý `NULL` & Dữ liệu Bẩn An toàn (`CLN-xx`):**
   - **Cột tiền tệ (`balance`, `hold_amount`, `accrued_interest`):** Nghiêm cấm tự động `COALESCE(NULL, 0.00)` âm thầm nếu chưa có biên bản xác nhận của Tài chính – Kế toán.
   - **Cột định danh duy nhất (`national_id`, `tax_code`, `phone`):** Nghiêm cấm điền chuỗi giả `'000000000'` vào cột có `UNIQUE` index; phải để `NULL` kèm cờ `rekyc_required = TRUE` hoặc sinh mã truy vết `LEGACY_MISSING_<cif_id>`.
4. **Cột Truy vết Nguồn gốc Bắt buộc:** Luôn lưu `legacy_record_id` và `migrated_batch_id` trên bảng Đích để tra cứu ngược sau Go-Live.

---

## 3. Khung Đối soát ETL 3 Tầng (`REC-xx`)

Không được phép ký `GO` mở hệ thống nếu chưa vượt qua tự động cả 3 tầng:
- **Tầng 1 — Phương trình Bảo toàn Số dòng (`COUNT`):**
  `Tổng bản ghi Nguồn - Bản ghi ngoài phạm vi (Archive) = Bản ghi nạp Đích + Bản ghi Cách ly đã duyệt` (Chênh lệch không giải trình = **`0`**).
- **Tầng 2 — Tổng Kiểm soát Tài chính (`0.00` Variance):**
  So khớp theo từng nhóm `(currency, product_code, status)`:
  - Chênh lệch `SUM(ledger_balance)` = **`0.00`**
  - Chênh lệch `SUM(available_balance)` = **`0.00`**
  - Chênh lệch `SUM(hold_amount)` = **`0.00`**
  - Chênh lệch `SUM(accrued_interest)` = **`0.0000`**
- **Tầng 3 — Kiểm thử Mẫu Chuẩn (`20–50` Golden Accounts):**
  Kiểm tra đăng nhập, hiển thị số dư, chặn phong tỏa và tạo bản ghi mới (kiểm tra `sequence` không đụng khóa cũ) trước khi mở tường lửa công khai.

---

## 4. Quản trị Điểm Không Thể Quay Lui (Point of No Return — PoNR)

- **Trước mốc PoNR** (DB Nguồn đang khóa `READ ONLY`, chưa có giao dịch khách hàng thật nào ghi nhận trên hệ thống Đích): **Rollback sạch** trong `15–30 phút` bằng cách trỏ lại API Gateway/DNS về hệ thống Nguồn và mở khóa `READ WRITE`.
- **Sau mốc PoNR** (Đã mở kênh giao dịch công khai và phát sinh bút toán tiền thật trên hệ thống Đích): **Cấm trỏ ngược trực tiếp về DB Nguồn** vì sẽ làm mất các giao dịch vừa phát sinh; phải xử lý theo kịch bản hotfix tiến (forward-fix) hoặc ngắt cầu chì (circuit-breaker) từng tính năng phụ.
