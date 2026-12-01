# PHÂN TÍCH KHOẢNG CÁCH (GAP 5 KHÍA CẠNH) & PHÂN TÍCH HƯỚNG ĐỐI TƯỢNG (OOA)

- **Tên dự án:** `<Tên dự án>`
- **Phiên bản:** `v1.0 (Draft)`
- **Ngày lập:** `<YYYY-MM-DD>`
- **Người lập (BA):** `<Tên BA>`

---

## 1. Bảng GAP Analysis 5 Khía Cạnh (`GAP-01..`)

> **Rào chắn bắt buộc:** Quét đủ 5 khía cạnh (`Quy trình`, `Hệ thống / Chức năng`, `Dữ liệu`, `Tích hợp`, `Con người & Vận hành / Đào tạo`). Cột `Khoảng cách (GAP)` chỉ mô tả *điểm thiếu/lệch* giữa As-Is và To-Be — tuyệt đối không nhảy cóc ghi giải pháp kỹ thuật vào cột GAP.

| Mã GAP | Khía cạnh | Hiện trạng (As-Is) | Mục tiêu (To-Be) | Khoảng cách (GAP) | Giải pháp đề xuất |
| :-: | :--- | :--- | :--- | :--- | :--- |
| `GAP-01` | **Quy trình (Process)** | Tiếp nhận thủ công qua giấy tờ/email, chuyển tiếp nhiều đầu mối `[CẦN XÁC NHẬN]` | Luồng số hóa khép kín từ nộp yêu cầu đến hậu kiểm 4 mắt (*Maker–Checker*) | Chưa có quy trình số hóa chuẩn, thiếu vòng lặp trả về / lý do từ chối chuẩn hóa | Thiết kế quy trình To-Be chuẩn BPMN, bộ mã lý do từ chối và SLA từng bước |
| `GAP-02` | **Hệ thống / Chức năng (System)** | Theo dõi bằng file Excel rời rạc; khách hàng không tự tra cứu được `[CẦN XÁC NHẬN]` | Có Customer App/Web tự phục vụ và Ops Portal nội bộ (*Verify → Approve*) | Thiếu hoàn toàn kênh tự phục vụ cho khách hàng và cổng Ops Portal có phân quyền RBAC | Xây dựng phân hệ Customer App/Web và phân hệ Ops Portal tra cứu/phê duyệt |
| `GAP-03` | **Dữ liệu (Data)** | Dữ liệu phi cấu trúc, trùng lặp hồ sơ, PII chưa mã hóa `[CẦN XÁC NHẬN]` | CSDL quan hệ chuẩn hóa, chống trùng định danh, mã hóa PII (`AES-256`) | Thiếu mô hình dữ liệu chuẩn, ràng buộc duy nhất và kịch bản chuyển đổi dữ liệu cũ (Migration) | Chuẩn hóa lược đồ dữ liệu, mã hóa trường nhạy cảm và lập kế hoạch làm sạch/migration |
| `GAP-04` | **Tích hợp (Integration)** | Các hệ thống nội bộ độc lập, phải nhập liệu lại thủ công `[CẦN XÁC NHẬN]` | Tích hợp API thời gian thực với hệ thống Core, định danh/OCR và cổng thông báo | Chưa có API kết nối trực tuyến, thiếu cơ chế chống trùng (`Idempotency Key`) và xử lý timeout/retry | Đặc tả hợp đồng REST API kèm `Idempotency Key`, ngưỡng timeout và hàng đợi retry |
| `GAP-05` | **Con người & Vận hành / Đào tạo (People & Ops)** | Duyệt hồ sơ cảm tính, chưa tách bạch người kiểm tra và người phê duyệt `[CẦN XÁC NHẬN]` | Áp dụng phân quyền Maker–Checker, ban hành SOP mới và đào tạo đội ngũ Ops | Nhân sự vận hành chưa được phân vai RBAC, chưa có SOP và tài liệu đào tạo hệ thống mới | Thiết lập ma trận phân quyền RBAC, biên soạn SOP vận hành và tổ chức đào tạo trước Go-live |

---

## 2. Phân tích Hướng Đối Tượng 5 Bước (OOA)

### 2.1. Danh sách Tác nhân (`Actors` — Người dùng & Hệ thống bên ngoài)

> **Quy tắc phân biệt Actor vs. Object:** Thực thể chỉ tương tác/kích hoạt từ bên ngoài mà hệ thống này **không** trực tiếp lưu trữ và quản lý vòng đời dữ liệu thì chỉ đặt ở bảng **Actors**, không đưa vào bảng Domain Objects.

| Mã Actor | Tên Tác nhân (Actor) | Phân loại | Tương tác / Sự kiện kích hoạt chính |
| :-: | :--- | :---: | :--- |
| `ACT-01` | Khách hàng (Customer) | Con người | Đăng ký, gửi hồ sơ/yêu cầu, tải tài liệu đính kèm, tra cứu trạng thái trên App/Web |
| `ACT-02` | Chuyên viên Kiểm tra — Verifier (Maker) | Con người | Tra cứu hồ sơ chờ xử lý và thực hiện hậu kiểm bước 1 trên Ops Portal |
| `ACT-03` | Cấp Phê duyệt — Approver (Checker) | Con người | Phê duyệt hoặc từ chối hồ sơ đã qua kiểm tra (nguyên tắc 4 mắt) trên Ops Portal |
| `ACT-04` | Hệ thống Core / Đối tác ngoài | Hệ thống ngoài | Xử lý xác thực/cấp phát tài nguyên qua API đồng bộ hoặc webhook callback |

### 2.2. Bảng Đối tượng Nghiệp vụ (`Domain Objects` — Có lưu trữ dữ liệu trong phạm vi hệ thống)

> **Quy tắc lọc Object:** Mọi dòng trong bảng dưới đây PHẢI thỏa công thức `Object = Attributes (dữ liệu lưu trữ) + Methods (hành vi/chuyển trạng thái)`. Không biến thuộc tính đơn lẻ (*Họ tên, SĐT*) hoặc tên phần mềm (*Mobile App, Ops Portal*) thành Object.

| Đối tượng (Object) | Thuộc tính (Attributes) | Hành vi / Phương thức (Methods) | Quan hệ (Relationships `1-1` / `1-N` / `N-M`) | Tác nhân liên quan (Actors) |
| :--- | :--- | :--- | :--- | :--- |
| `KhachHang` (`Customer`) | `customer_id`, `ho_ten`, `so_dien_thoai`, `so_cccd`, `email`, `trang_thai`, `ngay_tao` | `dangKy()`, `xacThucOTP()`, `capNhatHoSo()`, `tamKhoa()` | `1–N` với `HoSoYeuCau` | `ACT-01`, `ACT-02` |
| `HoSoYeuCau` (`ServiceRequest`) | `request_id`, `customer_id`, `trang_thai`, `ngay_nop`, `nguoi_kiem_tra`, `nguoi_phe_duyet`, `ma_ly_do_tu_choi` | `luuNhap()`, `nopHoSo()`, `hauKiem()`, `pheDuyet()`, `tuChoi()`, `huyHoSo()` | `N–1` với `KhachHang`; `1–N` với `TaiLieuDinhKem`; `1–N` với `NhatKyHeThong` | `ACT-01`, `ACT-02`, `ACT-03`, `ACT-04` |
| `TaiLieuDinhKem` (`AttachmentDocument`) | `doc_id`, `request_id`, `loai_giay_to`, `duong_dan_luu_tru`, `checksum`, `diem_ocr` | `taiLen()`, `kiemTraDinhDang()`, `bocTachOCR()`, `luuTru()` | `N–1` với `HoSoYeuCau` | `ACT-01`, `ACT-04` |
| `NhatKyHeThong` (`AuditLogEntry`) | `log_id`, `loai_doi_tuong`, `ma_doi_tuong`, `actor_id`, `hanh_dong`, `dia_chi_ip`, `thoi_gian` | `ghiNhanSuKien()`, `xuatBaoCaoAudit()` | `N–1` với `HoSoYeuCau` | `ACT-02`, `ACT-03` |

### 2.3. Ánh xạ Chức năng Hệ thống Dự kiến (`FR-xx` / `UC-xx`)

| Mã dự kiến | Phân hệ | Tên Chức năng / Use Case | Actor kích hoạt | Object & Method tương ứng |
| :-: | :---: | :--- | :---: | :--- |
| `UC-01` | Customer App | Nộp hồ sơ yêu cầu & tài liệu đính kèm | `ACT-01` | `HoSoYeuCau.nopHoSo()`, `TaiLieuDinhKem.taiLen()` |
| `UC-02` | Ops Portal | Hậu kiểm hồ sơ chờ duyệt (Maker) | `ACT-02` | `HoSoYeuCau.hauKiem()`, `NhatKyHeThong.ghiNhanSuKien()` |
| `UC-03` | Ops Portal | Phê duyệt / Từ chối hồ sơ (Checker) | `ACT-03` | `HoSoYeuCau.pheDuyet()`, `HoSoYeuCau.tuChoi()` |

### 2.4. Checklist Kiểm soát Chất lượng `Actor` vs. `Object`
- [x] Mọi dòng trong bảng **2.2 Domain Objects** đều được lưu trữ bền vững trong CSDL hệ thống và có đủ cả **Attributes** lẫn **Methods**.
- [x] Các trường thông tin (*Họ tên, SĐT, Địa chỉ*) đã được gom đúng vào cột `Attributes` của Object cha.
- [x] Ranh giới hệ thống (*Customer App, Ops Portal*) và hệ thống đối tác ngoài đã được loại khỏi danh sách Object.

---

## 3. Câu hỏi mở (`[CẦN XÁC NHẬN]`)

| Mã | Nội dung GAP / Đối tượng cần xác nhận thêm | Đầu mối phản hồi |
| :-: | :--- | :--- |
| `OQ-01` | `[CẦN XÁC NHẬN]` Xác nhận khối lượng dữ liệu lịch sử cần chuyển đổi (Data Migration) sang bảng `KhachHang` và `HoSoYeuCau` khi Go-live. | Trưởng nhóm IT / PO |
| `OQ-02` | `[CẦN XÁC NHẬN]` Xác nhận có trường hợp ngoại lệ nào cho phép 1 nhân viên kiêm cả `Verify` và `Approve`, hay bắt buộc tách 4 mắt 100%. | Pháp chế / Trưởng nhóm Ops |
