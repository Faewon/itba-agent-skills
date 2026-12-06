---
name: ba-risk-analysis
description: >-
  Kích hoạt khi yêu cầu "phân tích rủi ro", "sổ đăng ký rủi ro", "risk register", "biện pháp
  giảm thiểu rủi ro", "RAID log". Thực hiện Phân tích & Quản trị Rủi ro theo BABOK v3 (Tác vụ
  6.3 & Kỹ thuật 10.38): lập Sổ Đăng ký Rủi ro định lượng (RSK-xx) với điểm Mức độ rủi ro (Xác
  suất x Tác động), Ngưỡng chấp nhận rủi ro (Risk Tolerance), 5 Biện pháp xử lý chuẩn BABOK
  (Tránh, Chuyển giao, Giảm thiểu, Chấp nhận, Tăng cường), Chủ sở hữu rõ ràng và Nhật ký Giả
  định (ASM-xx), Ràng buộc (CON-xx), Phụ thuộc (DEP-xx), kiểm định bằng
  scripts/validate_risk_register.py.
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: "1.1.0"
  category: risk-governance
  sdlc_phase: phase-0-strategy
---

# Chuyên gia Phân tích Rủi ro & Sổ RAID (BABOK 6.3 & Kỹ thuật 10.38)

## Mục đích & Bối cảnh
Triển khai **BABOK® Guide v3 Tác vụ 6.3 (Assess Risks)** và **Kỹ thuật 10.38 (Risk Analysis & Management)** nhằm lượng hóa rủi ro (`Xác suất × Tác động = Điểm rủi ro`), đối chiếu **Ngưỡng chấp nhận rủi ro**, gán 1 trong **5 biện pháp xử lý chuẩn BABOK** và tách biệt rõ **Giả định (`ASM-xx`)**, **Ràng buộc (`CON-xx`)** và **Phụ thuộc (`DEP-xx`)**.

### Tài nguyên 5 Thành phần đi kèm
- **Mẫu Sổ Rủi ro & RAID:** [templates/risk-register-template.md](./templates/risk-register-template.md)
- **Hướng dẫn chấm điểm & 5 biện pháp xử lý:** [references/babok-risk-treatments-guide.md](./references/babok-risk-treatments-guide.md)
- **Ví dụ thực tế (eKYC):** [references/worked-example-ekyc-risks.md](./references/worked-example-ekyc-risks.md)
- **Ma trận chấm điểm tĩnh:** [assets/risk-scoring-matrix.json](./assets/risk-scoring-matrix.json)
- **Script kiểm định:** [scripts/validate_risk_register.py](./scripts/validate_risk_register.py)

### Khi KHÔNG dùng (Định tuyến âm)
- **KHÔNG dùng** để đánh giá tác động thay đổi 6 tầng của CR sau baseline → dùng `ba-change-request-impact`.

## Quy trình thực hiện
1. **Xác định Ngưỡng chấp nhận rủi ro (Risk Tolerance):** Công bố khẩu vị rủi ro của dự án (ví dụ: Thận trọng — bắt buộc giảm thiểu khi điểm `>= 12`).
2. **Lập Sổ Đăng ký Rủi ro định lượng (`RSK-01..`):** Chấm `Xác suất (1-5) × Tác động (1-5) = Điểm rủi ro`, chọn 1 trong 5 biện pháp (**Tránh / Chuyển giao / Giảm thiểu / Chấp nhận / Tăng cường**) và gán **Người phụ trách** cụ thể.
3. **Tách rõ Giả định (`ASM-xx`), Ràng buộc (`CON-xx`) và Phụ thuộc (`DEP-xx`):** Tham khảo [references/babok-risk-treatments-guide.md](./references/babok-risk-treatments-guide.md) và [references/worked-example-ekyc-risks.md](./references/worked-example-ekyc-risks.md).
4. **Kiểm định tự động:**
   ```bash
   python3 ./scripts/validate_risk_register.py <path/to/risk-register.md>
   ```

## Anti-Patterns & Hàng rào bảo vệ
- **TUYỆT ĐỐI KHÔNG liệt kê rủi ro mà thiếu Biện pháp xử lý chuẩn BABOK hoặc thiếu Chủ sở hữu cụ thể.**
- **TUYỆT ĐỐI KHÔNG để sai phép nhân `Xác suất × Tác động = Điểm rủi ro`.**
- **TUYỆT ĐỐI KHÔNG trộn lẫn Giả định (`ASM-xx`) với Ràng buộc cứng (`CON-xx`).**

## Đầu ra kỳ vọng
1. Sổ Đăng ký Rủi ro & Nhật ký RAID đạt chuẩn [scripts/validate_risk_register.py](./scripts/validate_risk_register.py).
2. **Bước tiếp theo:** Đưa kết quả rủi ro vào `ba-strategy-analysis` và `ba-business-case-value`.
