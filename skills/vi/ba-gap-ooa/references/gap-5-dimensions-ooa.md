# Tài liệu tham chiếu: GAP Analysis 5 khía cạnh & Quy tắc lọc OOA

## 1. Năm khía cạnh bắt buộc trong GAP Analysis

| # | Khía cạnh | Nội dung đối chiếu (As-Is vs. To-Be) | Điểm hay bị bỏ sót |
| :-: | :--- | :--- | :--- |
| 1 | **Quy trình (Process)** | Bước thủ công, chờ duyệt giấy tờ vs. luồng số hóa | Bỏ quên luồng từ chối / xử lý ngoại lệ |
| 2 | **Hệ thống (System)** | Phần mềm cũ / Excel vs. tính năng App & Ops Portal | Trộn lẫn khoảng cách của App với Ops Portal |
| 3 | **Dữ liệu (Data)** | Hồ sơ giấy, trùng lặp vs. dữ liệu chuẩn hóa, mã hóa PII | Quên bài toán chuyển đổi dữ liệu cũ (Migration) |
| 4 | **Tích hợp (Integration)** | Hệ thống rời rạc vs. API thời gian thực (OCR, Core, SMS) | Thiếu xử lý timeout / retry / đối soát |
| 5 | **Vận hành & Đào tạo** | Chưa rõ vai trò vs. phân quyền Maker–Checker, SOP, đào tạo | Bỏ qua đào tạo nhân viên Ops trước khi Go-live |

> **Mẹo thực hành:** Liệt kê đầy đủ cả 5 khía cạnh ở bước nháp trước, sau đó mới lọc trùng ở bước tổng hợp.

## 2. Checklist lọc Đối tượng OOA
- [ ] **Có phải Thuộc tính không?** (*Họ tên, Ngày sinh, Số CCCD*) → Đưa vào cột Attributes của Object cha.
- [ ] **Có phải Tên Hệ thống/App không?** (*ABC Mobile, Ops Portal*) → Đây là System Boundary, không phải Object.
- [ ] **Có bị trùng nghĩa không?** (*Khách hàng / Người dùng / Ứng viên*) → Gộp về một Object chuẩn duy nhất.
- [ ] **Đã suy ra Object ngầm định chưa?** (*"Khách hàng nộp hồ sơ eKYC"* → `HoSoMoTaiKhoan`, `GiayToTuyThan`, `TaiKhoanThanhToan`).
- [ ] **Có nằm trong System Scope không?** Chỉ giữ Object mà hệ thống này thực sự lưu trữ và quản lý vòng đời.

## 3. Ví dụ mẫu Bảng OOA (Mở tài khoản eKYC)

| Object | Thuộc tính chính (Attributes) | Hành vi chính (Methods) | Quan hệ (Relationships) |
| :--- | :--- | :--- | :--- |
| `KhachHang` | `customer_id`, `ho_ten`, `sdt`, `so_cccd`, `ngay_sinh`, `email` | `dangKy()`, `xacThucOTP()`, `capNhatThongTin()` | 1–N với `HoSoMoTaiKhoan` |
| `HoSoMoTaiKhoan` | `app_id`, `trang_thai`, `ngay_nop`, `ly_do_tu_choi`, `nguoi_duyet` | `nopHoSo()`, `hauKiem()`, `pheDuyet()`, `tuChoi()`, `hetHan()` | N–1 `KhachHang`, 1–1 `GiayToTuyThan` |
| `GiayToTuyThan` | `doc_id`, `loai_giay_to`, `anh_mat_truoc`, `anh_mat_sau`, `diem_ocr`, `diem_liveness` | `chupAnh()`, `docOCR()`, `kiemTraLiveness()` | 1–1 `HoSoMoTaiKhoan` |
| `TaiKhoanThanhToan` | `so_tai_khoan`, `cif`, `han_muc`, `trang_thai`, `ngay_mo` | `capSoTK()`, `kichHoat()`, `tamKhoa()` | 1–1 `HoSoMoTaiKhoan` |
