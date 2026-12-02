# Đặc tả Bảo vệ Dữ liệu Cá nhân, DPIA & Tuân thủ Pháp lý

## 1. Khung Pháp lý Áp dụng
- **Khung chuẩn:** Nghị định 13/2023/NĐ-CP (Việt Nam), GDPR, PDPA, PCI-DSS v4.0, ISO/IEC 27001.

## 2. Danh mục Dữ liệu Cá nhân (`PII-xx`) & Ma trận Cơ sở Pháp lý / Đồng ý
| Mã PII | Trường Dữ liệu | Phân loại | Cơ sở Pháp lý | Yêu cầu Đồng ý | Mã hóa Lưu trữ |
| :-: | :--- | :---: | :--- | :-: | :--- |
| `PII-01` | Số CCCD & Ảnh Sinh trắc học | Nhạy cảm | Nghĩa vụ Pháp lý + Đồng ý rõ ràng | Có (Tách rời) | `AES-256` + HSM |
| `PII-02` | Họ tên, SĐT, Email | Cơ bản | Thực hiện Hợp đồng | Opt-In Marketing riêng | `AES-256` / `TLS 1.3` |

## 3. Lịch Lưu trữ & SLA Xóa dữ liệu (DSAR / Right-to-Erasure)
- **Lưu trữ:** Hồ sơ KYC/AML lưu `10 năm` sau đóng tài khoản; log tiếp thị tự xóa sau `24 tháng` không tương tác.
- **DSAR:** Đáp ứng yêu cầu truy cập/xóa dữ liệu trong `72 giờ` (Nghị định 13) / `30 ngày` (GDPR) bằng ẩn danh hóa (anonymization) bảo toàn sổ cái kiểm toán.

## 4. Đánh giá Tác động DPIA & Biện pháp Giảm thiểu
| Rủi ro DPIA | Mức độ | Biện pháp Kiểm soát Kỹ thuật |
| :--- | :-: | :--- |
| Nhân viên vận hành xem trái phép ảnh sinh trắc học | Cao | Phân quyền RBAC tối thiểu, che mờ trên UI, lưu WORM Audit Log |
| Rò rỉ dữ liệu trên đường truyền hoặc bản sao lưu | Cao | Mã hóa `TLS 1.3`, bản sao lưu `AES-256`, quy trình báo sự cố `72 giờ` |

## 5. Kiểm soát Chuyển Dữ liệu Xuyên biên giới
- Cơ sở dữ liệu PII đặt trong nước; mọi dữ liệu phân tích chuyển ra ngoài bắt buộc ẩn danh hóa trước, ký SCC và lập Hồ sơ đánh giá tác động chuyển dữ liệu xuyên biên giới.
