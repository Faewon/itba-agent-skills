# ĐẶC TẢ CHUYỂN ĐỔI DỮ LIỆU (DMS), ĐỐI SOÁT & KỊCH BẢN CUTOVER GO-LIVE

- **Tên dự án:** `<Hệ thống Nguồn -> Hệ thống Đích>`
- **Phiên bản:** `v1.0 (Bản nháp)`
- **Tác giả (BA):** `<Tên BA>`
- **Khung giờ Cutover dự kiến:** `<YYYY-MM-DD HH:MM – HH:MM UTC+07:00>` (`[CẦN XÁC NHẬN]`)

---

## 1. Phạm vi Chuyển đổi, Chiến lược & Thứ tự Nạp (Migration Scope)
- **Chiến lược chuyển đổi:** `<Big-Bang trong khung bảo trì / Cuốn chiếu theo đợt / Chạy song song>`
- **Dữ liệu trong phạm vi (Nạp vào DB OLTP Đích):** `<Bản ghi đang hoạt động + bản ghi đóng trong X tháng [CẦN XÁC NHẬN]>`
- **Dữ liệu ngoài phạm vi / Lưu trữ lạnh:** `<Bản ghi lịch sử cũ hơn X tháng chuyển sang Cold Archive>`
- **Thứ tự nạp theo phụ thuộc Khóa ngoại:**
  1. `STEP-L1`: Bảng danh mục tham chiếu & Mã kế toán
  2. `STEP-L2`: Dữ liệu gốc Khách hàng / Đối tác
  3. `STEP-L3`: Tài khoản / Hợp đồng & Số dư tài chính
  4. `STEP-L4`: Khoản phong tỏa / Giao dịch đang treo

---

## 2. Bảng Ánh xạ Dữ liệu Nguồn–Đích (DMS — `MAP-xx`)

| Mã Map | Bảng.Cột Nguồn (`Kiểu`) | Bảng.Cột Đích (`Kiểu & Ràng buộc`) | Quy tắc Biến đổi / Ánh xạ Danh mục | Xử lý Null & Dữ liệu bẩn (`CLN-xx`) |
| :-: | :--- | :--- | :--- | :--- |
| `MAP-01` | `legacy_cust.cust_id` (`VARCHAR(12)`) | `customers.legacy_id` (`VARCHAR(12) UNIQUE NOT NULL`) | `TRIM(cust_id)`; sinh khóa chính UUID mới tại bảng đích | Bắt buộc (`0` dòng null) |
| `MAP-02` | `legacy_acct.status_cd` (`CHAR(1)`) | `accounts.status` (`VARCHAR(16) NOT NULL`) | `'A'->'ACTIVE'`, `'F'->'FROZEN'`, `'C'->'CLOSED'` | Đưa mã nháp lạ vào bảng cách ly theo `CLN-01` |
| `MAP-03` | `legacy_acct.curr_bal` (`DECIMAL(18,2)`) | `accounts.ledger_balance` (`DECIMAL(18,2) NOT NULL`) | Sao chép nguyên vẹn `DECIMAL(18,2)` | Dừng batch ngay nếu gặp `NULL` (`CLN-02`) |

---

## 3. Quy tắc Làm sạch, Giá trị Mặc định & Cách ly Dữ liệu (`CLN-xx`)
- **`CLN-01` (Mã trạng thái cũ không hợp lệ / bản ghi nháp):** `<Quy tắc cách ly bản ghi nháp có số dư 0.00 sang bảng etl_quarantine>`
- **`CLN-02` (Cột tiền tệ bắt buộc & Cột PII duy nhất):** Cấm điền hằng số giả vào cột `UNIQUE` PII; để `NULL` kèm cờ `reverify_required = TRUE` (`[CẦN XÁC NHẬN]` với Tuân thủ).
- **`CLN-03` (Chuẩn hóa bảng mã tiếng Việt):** Chuyển đổi chuỗi sang chuẩn `UTF-8 NFC` và cắt khoảng trắng thừa.

---

## 4. Điểm Kiểm soát Đối soát Trước & Sau ETL (`REC-xx`)

| Mã đối soát | Tầng đối soát | Công thức Kiểm soát (`Nguồn vs. Đích`) | Sai số cho phép | Vai trò Ký duyệt |
| :-: | :--- | :--- | :---: | :--- |
| `REC-01` | Số lượng bản ghi (`COUNT`) | `COUNT(Nguồn trong phạm vi) - COUNT(Cách ly đã duyệt) = COUNT(Đích đã nạp)` | **`0` dòng** | ITBA + Data Lead |
| `REC-02` | Tổng số dư tài chính (`SUM`) | `SUM(CAST(Nguồn curr_bal AS DECIMAL(18,2))) = SUM(Đích ledger_balance)` theo loại tiền/trạng thái | **`0.00`** | Kế toán trưởng |
| `REC-03` | Kiểm thử mẫu chuẩn (Golden Sample) | Kiểm tra đầu-cuối trên UI/API với `20+` tài khoản đại diện | `100% ĐẠT` | Vận hành + QA Lead |

---

## 5. Kịch bản Cutover Từng Phút & Cổng Go/No-Go

| Bước | Khung giờ (`UTC+07:00`) | Hoạt động Cutover | Phụ trách | Tiêu chí Hoàn thành |
| :-: | :---: | :--- | :--- | :--- |
| `CUT-01` | `00:00 – 00:20` | **Đóng băng dữ liệu (Data Freeze):** Chặn ghi từ bên ngoài, dừng job/webhook, xả queue, khóa DB Nguồn `READ ONLY`. | Infra Lead | `0` phiên ghi đang mở |
| `CUT-02` | `00:20 – 00:35` | **Chụp Baseline Trước ETL:** Xuất tổng số dòng và tổng số dư gốc trên DB Nguồn đã đóng băng. | DBA + Kế toán | Biên bản baseline đã ký |
| `CUT-03` | `00:35 – 02:30` | **Thực thi ETL & Reset Sequence:** Chạy `STEP-L1..L4`, cập nhật lại `sequence` / `index`. | ETL Lead | Mã thoát `0` |
| `CUT-04` | `02:30 – 03:30` | **Đối soát & Smoke Test:** Thực thi bộ SQL `REC-01..03` và kiểm thử nghiệp vụ cốt lõi. | ITBA + QA + Kế toán | Khớp số dòng & tổng `0.00` |
| `CUT-05` | `03:30 – 03:45` | **Cổng Go / No-Go (Điểm không thể quay lui PoNR = `03:45`):** Họp chốt quyết định mở hệ thống hay quay lui. | Chỉ huy Cutover | Ký `GO` hoặc kích hoạt Rollback |
| `CUT-06` | `03:45 – 04:30` | **Mở Luồng Giao dịch & Hypercare:** Chuyển API Gateway/DNS sang hệ thống Đích, gỡ banner bảo trì, theo dõi TPS. | Infra + War Room | Giao dịch thật ổn định |

---

## 6. Kế hoạch Quay lui & Hoàn tác (`Rollback Plan — RBK-xx`)
- **Điều kiện kích hoạt quay lui (Trước Điểm không thể quay lui PoNR):**
  1. Bất kỳ sai lệch số dòng chưa giải trình (`REC-01 <> 0`) hoặc sai lệch tổng số dư tài chính (`REC-02 <> 0.00`).
  2. Lỗi nghiêm trọng (`Sev-1`) khi smoke test hoặc thời gian chạy ETL trễ qua mốc PoNR `03:45`.
- **Các bước quay lui (`RBK-01..03` — Quỹ dự phòng `45 phút`):**
  - `RBK-01`: Giữ nguyên chế độ bảo trì kênh giao dịch; cô lập môi trường Đích.
  - `RBK-02`: Giữ/khôi phục định tuyến API Gateway & DNS về DB Nguồn nguyên vẹn và mở lại quyền `READ WRITE`.
  - `RBK-03`: Bật lại tiến trình ngầm hệ thống cũ, chạy smoke test xác nhận và gỡ thông báo bảo trì.
- **Quy tắc sau mốc PoNR:** Khi đã mở luồng và phát sinh giao dịch tiền thật trên hệ thống Đích, nghiêm cấm rollback toàn bộ CSDL về hệ thống cũ; xử lý sự cố bằng bản vá tiến (forward-fix) hoặc ngắt tính năng cục bộ.
