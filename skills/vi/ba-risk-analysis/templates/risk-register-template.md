# Sổ Đăng ký Rủi ro & Nhật ký RAID

- **Tên dự án:** `<Tên dự án>`
- **Ngưỡng chấp nhận rủi ro (Risk Tolerance):** Thận trọng (Bắt buộc giảm thiểu với điểm rủi ro `>= 12`)

---

## 1. Sổ Đăng ký Rủi ro Định lượng (`RSK-xx`)

| Mã rủi ro | Mô tả rủi ro | Xác suất (1-5) | Tác động (1-5) | Điểm rủi ro | Biện pháp xử lý | Kế hoạch ứng phó / Giảm thiểu | Người phụ trách |
| :-: | :--- | :-: | :-: | :-: | :-: | :--- | :--- |
| `RSK-01` | Dịch vụ OCR / Liveness đối tác bị chậm hoặc gián đoạn giờ cao điểm | 4 | 4 | 16 | Giảm thiểu | Cấu hình timeout 3s, retry 2 lần và tự động chuyển hàng đợi duyệt tay | Tech Lead |
| `RSK-02` | Nhân sự thu thập ảnh giấy tờ khách hàng qua chat ngoài rồi tải hộ | 4 | 5 | 20 | Tránh | Khóa hoàn toàn tải hộ trên Ops Portal; bắt buộc khách hàng tự bổ sung trên App | Compliance Lead |
| `RSK-03` | Cổng SMS bên thứ 3 trễ tin nhắn OTP | 3 | 3 | 9 | Chuyển giao | Ràng buộc phạt SLA hợp đồng và tích hợp cổng SMS dự phòng | Ops Manager |

---

## 2. Giả định (`ASM-xx`), Ràng buộc (`CON-xx`) & Phụ thuộc (`DEP-xx`)
- **`ASM-01` (Giả định):** Đối tác OCR đảm bảo uptime `>= 99.9%` và p95 `< 2.5s`.
- **`CON-01` (Ràng buộc):** Toàn bộ PII mã hóa `AES-256` và lưu trữ trong lãnh thổ theo quy định pháp luật.
- **`DEP-01` (Phụ thuộc):** Môi trường sandbox API tạo CIF Core Banking bàn giao trước SIT 4 tuần.
