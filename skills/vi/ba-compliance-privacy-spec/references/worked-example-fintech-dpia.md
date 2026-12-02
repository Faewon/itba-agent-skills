# Ví dụ Thực tế: Hồ sơ DPIA Ngân hàng số eKYC (`PII-01`..`PII-03`)

- **`PII-01` (CCCD & Ảnh Sinh trắc học — Dữ liệu Nhạy cảm):** Thu thập theo nghĩa vụ KYC/AML + đồng ý rõ ràng; mã hóa `AES-256-GCM` bằng khóa HSM; lưu `10 năm` sau khi đóng tài khoản.
- **`PII-02` (SĐT & Email — Dữ liệu Cơ bản):** Cơ sở thực hiện hợp đồng cho OTP/cảnh báo; marketing dùng checkbox opt-in riêng; xử lý yêu cầu xóa DSAR trong `72 giờ` (Nghị định 13).
- **`PII-03` (Kiểm soát Xuyên biên giới):** Không chuyển ảnh sinh trắc học thô ra khỏi hạ tầng trong nước.
