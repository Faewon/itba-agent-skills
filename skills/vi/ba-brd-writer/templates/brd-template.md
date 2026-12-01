# TÀI LIỆU ĐẶC TẢ YÊU CẦU NGHIỆP VỤ (BUSINESS REQUIREMENTS DOCUMENT — BRD)

- **Tên dự án:** `<Tên dự án>`
- **Phiên bản:** `v1.0 (Draft)`
- **Ngày lập:** `<YYYY-MM-DD>`
- **Người lập (BA):** `<Tên BA>`

---

## 1. Tổng quan & Mục tiêu kinh doanh
- **Bối cảnh & Vấn đề hiện tại (As-Is):** Tóm tắt điểm nghẽn vận hành hiện tại và lý do hình thành dự án (gắn `[CẦN XÁC NHẬN]` cho các số liệu baseline chưa kiểm chứng).
- **Mục tiêu kinh doanh (Business Objectives & KPI):**
  - `OBJ-01`: Rút ngắn thời gian xử lý toàn trình xuống `< 3 phút` `[CẦN XÁC NHẬN]` trong vòng 3 tháng sau Go-live.
  - `OBJ-02`: Đạt tỷ lệ hoàn tất hồ sơ trên kênh số `>= 80%` `[CẦN XÁC NHẬN]` đồng thời tuân thủ 100% quy định pháp lý.

---

## 2. Phạm vi dự án (Project Scope)

### 2.1. Trong phạm vi — In-Scope (Phase hiện tại)
- **Phân hệ Khách hàng (Customer App / Web):** Luồng tự phục vụ đăng ký/nộp hồ sơ, kiểm tra dữ liệu đầu vào, theo dõi trạng thái, nhận thông báo.
- **Phân hệ Vận hành (Ops Portal nội bộ):** Tra cứu đa tiêu chí, luồng duyệt 4 mắt **Maker–Checker (Verify → Approve / Reject)** kèm bộ mã lý do từ chối chuẩn hóa, phân quyền RBAC và lưu vết Audit Log bất biến.

### 2.2. Ngoài phạm vi — Out-of-Scope (Để Phase sau / Không làm)
- Nhóm khách hàng tổ chức/đặc thù, hệ thống báo cáo BI nâng cao và công cụ cấu hình chiến dịch khuyến mãi động (dời sang Phase 2).

---

## 3. Các bên liên quan chính (Key Stakeholders)

| STT | Vai trò / Đơn vị | Mối quan tâm chính | Thẩm quyền phê duyệt |
| :-: | :--- | :--- | :--- |
| 1 | Nhà tài trợ dự án (Sponsor) | Hiệu quả đầu tư (ROI), ngân sách, mốc Go-live | Phê duyệt chủ trương & ngân sách |
| 2 | Product Owner / Trưởng nghiệp vụ | Hành trình khách hàng, phạm vi MVP, chỉ số chuyển đổi | Ký duyệt BRD & nghiệm thu UAT |
| 3 | Bộ phận Vận hành (Ops) | Thao tác hậu kiểm *Verify → Approve* nhanh, bộ lọc tra cứu sát thực tế | Rà soát luồng Ops Portal |
| 4 | Pháp chế, Tuân thủ & Bảo mật | Quy định pháp luật, bảo vệ PII, lưu trữ Audit Log | Ký duyệt Tuân thủ & An toàn thông tin |

---

## 4. Luật nghiệp vụ (`BR` — Business Rules)

| Mã BR | Tên luật nghiệp vụ | Mô tả chi tiết điều kiện & ngoại lệ | Nguồn / Văn bản |
| :-: | :--- | :--- | :--- |
| `BR-01` | Điều kiện hợp lệ & Xác thực định danh | Chỉ hồ sơ thỏa điều kiện độ tuổi/pháp lý và vượt qua bước xác thực mới được kích hoạt; trường hợp nghi ngờ chuyển sang hàng đợi hậu kiểm `[CẦN XÁC NHẬN]`. | Quy định Pháp chế / PO |
| `BR-02` | Nguyên tắc 4 mắt (Maker–Checker) | Trên Ops Portal, tài khoản thực hiện kiểm tra bước 1 (`Verifier`) và tài khoản phê duyệt cuối (`Approver`) bắt buộc là 2 nhân sự độc lập. | Quy định Kiểm soát Rủi ro |

---

## 5. Yêu cầu chức năng (`FR` — Function List)

> **Rào chắn MoSCoW:** Tỷ lệ dòng `Must` phải `<= 70%` tổng số FR để tránh lạm phát phạm vi MVP. Luôn tách rõ phân hệ `App` vs. `Ops Portal`.

| Mã FR | Phân hệ (`App` / `Ops Portal`) | Nhóm chức năng | Mô tả yêu cầu | Ưu tiên (MoSCoW) | Liên kết BR / OBJ |
| :-: | :---: | :--- | :--- | :---: | :---: |
| `FR-01` | App | Nộp hồ sơ | Cho phép khách hàng nhập thông tin, tải tài liệu/giấy tờ và kiểm tra hợp lệ tức thời trên thiết bị. | Must | `BR-01`, `OBJ-01` |
| `FR-02` | Ops Portal | Hậu kiểm & Phê duyệt | Hỗ trợ tra cứu hồ sơ theo Họ tên / SĐT / CCCD / Trạng thái / Khoảng ngày và thực hiện luồng **Verify → Approve / Reject** theo mã lý do chuẩn hóa. | Must | `BR-02`, `OBJ-02` |
| `FR-03` | App | Theo dõi trạng thái | Cho phép khách hàng xem tiến độ xử lý theo thời gian thực và nhận thông báo Push/SMS khi hồ sơ đổi trạng thái. | Should | `OBJ-02` |
| `FR-04` | Ops Portal | Xuất dữ liệu đối soát | Cho phép Trưởng ca Ops xuất danh sách hồ sơ theo bộ lọc (đã che PII nhạy cảm) ra CSV phục vụ đối soát cuối ngày. | Could | `BR-02` |

---

## 6. Yêu cầu phi chức năng (`NFR` — Non-Function List)

> **Rào chắn lượng hóa:** Mọi dòng NFR BẮT BUỘC có con số đo lường hoặc chuẩn mã hóa/kiến trúc cụ thể — tuyệt đối không viết mơ hồ kiểu *"nhanh, bảo mật cao, dễ dùng"*.

| Mã NFR | Nhóm (Perf/Sec/SLA/Integrity) | Chỉ tiêu lượng hóa cụ thể | Phương pháp kiểm chứng |
| :-: | :---: | :--- | :--- |
| `NFR-01` | Performance & Scalability | Thời gian phản hồi API tra cứu `p95 < 1.0s` (`< 3.0s` với tác vụ OCR/eKYC), chịu tải đồng thời `1,000 CCU` với tỷ lệ lỗi `< 1%` `[CẦN XÁC NHẬN]`. | Kiểm thử chịu tải (k6 / JMeter) |
| `NFR-02` | Availability & Recovery | Uptime đạt `>= 99.9%`/tháng; chỉ tiêu khôi phục thảm họa `RPO <= 15 phút` và `RTO <= 2h` `[CẦN XÁC NHẬN]`. | Diễn tập failover & giám sát SLA |
| `NFR-03` | Security & Data Integrity | Mã hóa đường truyền `TLS 1.3`, mã hóa PII tại mức lưu trữ bằng `AES-256`, bắt buộc `Idempotency Key` cho mọi API ghi/tạo giao dịch và lưu `Audit Log` tối thiểu `5 năm`. | Pentest bảo mật & Integration Test |

---

## 7. Giả định, Rủi ro Bảo mật & Câu hỏi mở
- **Giả định & Ràng buộc:** Môi trường Sandbox và tài liệu API của hệ thống Core / đối tác ngoài sẵn sàng trước giai đoạn SIT `[CẦN XÁC NHẬN]`.
- **Cảnh báo Bảo mật / Data Integrity (Khuyến nghị từ chối khéo):** Từ chối yêu cầu cho phép nhân viên nhận ảnh giấy tờ tùy thân (CCCD/KYC) của khách hàng qua ứng dụng chat ngoài (Zalo/Messenger) để upload hộ lên Ops Portal; thay bằng cơ chế gửi đường link bảo mật để khách hàng tự bổ sung trực tiếp trên App/Web.
- **Câu hỏi mở (`[CẦN XÁC NHẬN]`):**
  1. `OQ-01`: `[CẦN XÁC NHẬN]` Xác nhận ngưỡng CCU đỉnh điểm giờ cao điểm và khung giờ bảo trì định kỳ với bộ phận Hạ tầng IT.
  2. `OQ-02`: `[CẦN XÁC NHẬN]` Xác nhận thời hạn lưu trữ tối thiểu đối với hồ sơ bị từ chối theo quy định của Pháp chế.
