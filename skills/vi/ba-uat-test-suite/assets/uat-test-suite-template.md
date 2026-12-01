# KẾ HOẠCH KIỂM THỬ NGHIỆM THU (UAT), MA TRẬN RTM & BỘ TEST CASE

- **Dự án / Phiên bản:** `<Tên dự án>`
- **Phiên bản tài liệu:** `v1.0 (Bản nháp)`
- **Tác giả (BA):** `<Tên BA>`
- **Môi trường & Thời gian UAT:** `<URL UAT / Cấu hình Sandbox>` (`[CẦN XÁC NHẬN]`)

---

## 1. Tiêu chí Bắt đầu & Tiêu chí Kết thúc UAT
- **Tiêu chí bắt đầu (Entry Criteria):**
  - `100%` kịch bản SIT đã chạy xong, `0` lỗi mức Blocker/Critical tồn đọng.
  - Đã chuẩn bị đủ dữ liệu giả lập, tài khoản test phân quyền (`Maker`, `Checker`, `Viewer`) và kết nối sandbox.
- **Tiêu chí kết thúc (Exit Criteria):**
  - `100%` kịch bản thuộc nhóm `Must-Have` `FR-xx` đạt `PASS`; `0` lỗi Critical và `0` lỗi Major mở.
  - Đầy đủ chữ ký xác nhận tại Biên bản Nghiệm thu của PO, Vận hành và Tuân thủ.

---

## 2. Ma trận Truy vết Yêu cầu 2 Chiều (RTM)

| Mục tiêu | Mã BR | Mã FR | Mã UC / US | Danh sách Kịch bản UAT (`TC-xx`) |
| :-: | :-: | :-: | :-: | :--- |
| `OBJ-01` | `BR-01` | `FR-01` | `UC-01`, `US-01` | `TC-01` (Happy Path), `TC-02` (Tiêu cực), `TC-03` (Giá trị biên) |
| `OBJ-01` | `BR-02` | `FR-02` | `UC-02`, `US-02` | `TC-04` (Thay thế), `TC-05` (RBAC/4 mắt), `TC-06` (Đồng thời) |

---

## 3. Ma trận Dữ liệu Test Giả lập (Không dùng PII thật)

| Nhân vật / Tài khoản | Quyền / Trạng thái | Định danh Giả lập | Mục đích Kiểm thử |
| :--- | :--- | :--- | :--- |
| `Khách hàng A` | Hợp lệ (`>= 18 tuổi`) | SĐT `0900000001` | Luồng chính & Chống bấm đúp (`TC-01`, `TC-06`) |
| `Khách hàng B` | Sát biên (`17 tuổi 364 ngày`) | SĐT `0900000002` | Kiểm thử giá trị biên độ tuổi (`TC-03`) |
| `Maker 01` / `Checker 02` | `ROLE_MAKER` / `ROLE_CHECKER` | `maker01` / `checker02` | Duyệt 4 mắt & chặn tự duyệt (`TC-04`, `TC-05`) |

---

## 4. Bộ Kịch bản Kiểm thử Nghiệm thu 6 Nhóm (`TC-xx`)

| Mã TC | Nhóm kiểm thử | Mã FR / UC / BR | Điều kiện tiên quyết | Các bước thực hiện | Kết quả mong đợi (UI + CSDL + Mã lỗi) | Kết quả |
| :-: | :---: | :---: | :--- | :--- | :--- | :---: |
| `TC-01` | Happy Path | `FR-01`, `UC-01`, `BR-01` | Tài khoản hợp lệ đã đăng nhập | Nhập dữ liệu chuẩn và bấm gửi | Trạng thái chuyển sang `COMPLETED`; lưu đủ bản ghi | `CHỜ CHẠY` |
| `TC-02` | Tiêu cực | `FR-01`, `UC-01`, `BR-01` | Đang ở màn hình giao dịch | Nhập sai định dạng / mã OTP hết hạn | Chặn lại kèm thông báo lỗi cụ thể; không đổi trạng thái | `CHỜ CHẠY` |
| `TC-03` | Giá trị biên (BVA) | `FR-01`, `UC-01`, `BR-01` | Bộ dữ liệu sát biên (`min-1`, `min`, `max`, `max+1`) | Thử lần lượt từng mốc biên | Từ chối `min-1` & `max+1` (`422`); chấp nhận `min` & `max` | `CHỜ CHẠY` |
| `TC-04` | Luồng thay thế | `FR-02`, `UC-02`, `BR-02` | Hồ sơ chờ thẩm định tay | `maker01` kiểm tra, `checker02` phê duyệt | Hồ sơ sang `APPROVED`; log lưu đủ 2 nhân viên | `CHỜ CHẠY` |
| `TC-05` | RBAC / 4 mắt | `FR-02`, `UC-02`, `BR-02` | Hồ sơ do `maker01` vừa kiểm tra | Chính `maker01` bấm phê duyệt | Chặn cứng `403 ERR_SOD_SELF_APPROVAL` | `CHỜ CHẠY` |
| `TC-06` | Đồng thời | `FR-02`, `UC-02` | Gửi song song 2 lệnh trùng `Idempotency-Key` | Bấm gửi đồng thời | Chỉ sinh đúng `1` giao dịch; lệnh trùng được khử an toàn | `CHỜ CHẠY` |

---

## 5. Biên bản Ký duyệt Nghiệm thu UAT (Sign-Off)

| Vai trò Phê duyệt | Họ và Tên | Quyết định (`ĐỒNG Ý / TỪ CHỐI`) | Chữ ký / Ngày |
| :--- | :--- | :---: | :---: |
| Product Owner / Chủ dự án | `<Họ tên>` | `CHỜ KÝ` | `<YYYY-MM-DD>` |
| Đại diện Vận hành / Tuân thủ | `<Họ tên>` | `CHỜ KÝ` | `<YYYY-MM-DD>` |
| Trưởng nhóm QA / UAT | `<Họ tên>` | `CHỜ KÝ` | `<YYYY-MM-DD>` |
