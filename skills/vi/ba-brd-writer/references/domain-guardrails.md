# Domain Guardrails & Checklist Bảo mật theo Ngành (cho BRD)

Khi viết BRD cho các ngành đặc thù, BA chủ động đối chiếu bảng dưới đây để không bỏ sót Business Rules (`BR`), NFR và rủi ro tuân thủ.

---

## 1. Banking / FinTech (eKYC, Ví điện tử, Thanh toán, Tín dụng)
- **Định danh & Bảo mật (Security & Compliance):**
  - Không cho phép nhân viên nhận ảnh CCCD/KYC qua ứng dụng chat ngoài (Zalo, Messenger) để upload hộ lên Ops Portal (vi phạm **Security** và **Data Integrity**).
  - Yêu cầu kiểm tra Liveness (chống giả mạo ảnh chụp màn hình/mặt nạ) và lưu vết **Audit Log** không thể sửa đổi (Ai, làm gì, thời gian, IP/Device ID).
  - Mã hóa dữ liệu định danh cá nhân (**PII**: CCCD, SĐT, địa chỉ) ở cả truyền tải (`TLS 1.3`) và lưu trữ (`AES-256`).
- **Toàn vẹn giao dịch (Transactional Integrity):**
  - Bắt buộc `Idempotency Key` cho mọi API tạo giao dịch/hồ sơ/giải ngân để chống gửi trùng (*double-submit*) khi mạng chập chờn.
  - Quy tắc **Maker – Checker (4 mắt)** trên Ops Portal cho thao tác phê duyệt hạn mức, mở khóa tài khoản, hoàn tiền lớn.
  - Phải định nghĩa rõ **Timeout & Retry** khi gọi đối tác ngoài (OCR, Core Banking, Cổng thanh toán).

## 2. SaaS / B2B Enterprise (HRM, CRM, ERP)
- **Phân quyền & Đa khách hàng (RBAC & Multi-tenancy):**
  - Nêu rõ ma trận phân quyền theo vai trò (`Admin / Manager / Staff / Auditor`) và cô lập dữ liệu giữa các công ty/chi nhánh (*tenant isolation*).
- **Dữ liệu & Tích hợp:**
  - Nêu rõ cơ chế Import/Export (Excel/CSV, giới hạn dung lượng, báo lỗi theo từng dòng), chính sách xóa mềm (*Soft Delete*) để giữ lịch sử kế toán/nhân sự.

## 3. Healthcare (Đặt lịch khám, Hồ sơ bệnh án)
- **Quyền riêng tư hồ sơ sức khỏe:** Chỉ bác sĩ phụ trách và bệnh nhân được xem kết quả khám; tách quyền Lễ tân (chỉ xem lịch hẹn) với Bác sĩ (xem bệnh án).
- **Tranh chấp khung giờ (Concurrency):** Xử lý khóa tạm khung giờ (*slot locking* 5–10 phút) khi 2 bệnh nhân cùng chọn 1 bác sĩ tại cùng thời điểm.
