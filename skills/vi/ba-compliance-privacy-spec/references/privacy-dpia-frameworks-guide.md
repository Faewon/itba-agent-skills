# Tham khảo: Khung Pháp lý Bảo vệ Dữ liệu (Nghị định 13, GDPR, PDPA, APPI, PIPL) & DPIA

## 1. Yêu cầu Trọng yếu Theo Khu vực
- **Nghị định 13/2023/NĐ-CP (Việt Nam):** Tách bạch Dữ liệu cá nhân cơ bản vs. Nhạy cảm; bắt buộc lập Hồ sơ Đánh giá tác động xử lý (DPIA) và Hồ sơ chuyển dữ liệu ra nước ngoài nộp trong `60 ngày`; phản hồi yêu cầu DSAR & thông báo vi phạm trong `72 giờ`.
- **GDPR (EU):** Cơ sở pháp lý rõ ràng, đồng ý tách rời, DSAR `30 ngày`, thông báo sự cố `72 giờ`, điều khoản hợp đồng chuẩn (SCC) khi chuyển xuyên biên giới.
- **PDPA / APPI / PIPL:** Giới hạn mục đích thu thập, mã hóa `TLS 1.3` / `AES-256`, nhật ký kiểm toán truy cập.

## 2. Xử lý Xung đột Giữa Quyền Xóa và Lưu trữ Luật định
- Không xóa cứng dòng giao dịch kế toán/AML trong thời hạn lưu trữ luật định (`5–10 năm`); thực hiện ẩn danh hóa/crypto-shredding khóa định danh để xóa PII mà vẫn giữ tổng số liệu đối soát.
