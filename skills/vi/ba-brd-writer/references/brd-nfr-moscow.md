# Tài liệu tham chiếu: Chuẩn hóa NFR, MoSCoW & App vs. Ops Portal

## 1. Cách lượng hóa NFR (Không viết chung chung)

| Nhóm NFR | Viết sai (Mơ hồ) | Viết đúng (Lượng hóa & Kiểm thử được) |
| :--- | :--- | :--- |
| **Performance** | Hệ thống phản hồi nhanh | Thời gian phản hồi API p95 `< 1.0 giây` cho thao tác tra cứu, `< 3.0 giây` cho OCR/eKYC |
| **Scalability / CCU** | Chịu tải tốt giờ cao điểm | Đáp ứng tối thiểu `1,000 CCU` (Concurrent Users) không suy giảm hiệu năng quá 10% |
| **Availability (SLA)** | Hệ thống luôn hoạt động | Uptime đạt `99.9%` / tháng (downtime kế hoạch ngoài khung giờ 00:00–04:00) |
| **Data Integrity** | Không bị trùng giao dịch | Mọi API tạo giao dịch/hồ sơ bắt buộc dùng `Idempotency Key` chống double-submit |
| **Security & PII** | Hệ thống bảo mật cao | Mã hóa đường truyền TLS 1.3; mã hóa PII/CCCD tại rest (AES-256); token JWT hết hạn sau `15 phút`; ghi đủ Audit Log (Ai làm gì, lúc nào, từ IP nào) |

## 2. Nguyên tắc ưu tiên MoSCoW
- **M — Must Have:** Bắt buộc phải có để Go-live / đạt mục tiêu pháp lý hoặc nghiệp vụ cốt lõi.
- **S — Should Have:** Rất quan trọng nhưng có thể xử lý tạm thời (*workaround*) nếu sát hạn.
- **C — Could Have:** Làm tăng trải nghiệm, làm nếu còn thời gian/nguồn lực.
- **W — Won't Have (this time):** Chốt rõ **không làm ở Phase hiện tại** để tránh phình phạm vi (*scope creep*).

## 3. Nguyên tắc tách App (End-User) vs. Ops Portal (Nội bộ)
- **Customer App / Web:** Chỉ chứa thao tác tự phục vụ của khách hàng (đăng ký, nhập thông tin, chụp giấy tờ, theo dõi trạng thái, nhận thông báo).
- **Ops Portal (Back-office):**
  - Tra cứu hồ sơ theo các trường thực tế (*Họ tên, SĐT, CCCD, Trạng thái, Khoảng ngày*) — tránh bắt buộc mã nội bộ chưa sinh (như `CIF` khi hồ sơ mới mở).
  - Tách quyền **Verify (Kiểm tra) → Approve (Phê duyệt)** theo nguyên tắc 4 mắt (*Maker–Checker*).
  - Bắt buộc có **Audit Log** và **Lý do từ chối chuẩn hóa** (tránh nhập tự do gây sai lệch báo cáo).
- **Quy tắc Security Gate:** Từ chối khéo yêu cầu cho phép nhân viên nhận tài liệu nhạy cảm qua kênh chat ngoài (Zalo/Messenger) để upload hộ lên Ops Portal — vi phạm **Security** và **Data Integrity**.
