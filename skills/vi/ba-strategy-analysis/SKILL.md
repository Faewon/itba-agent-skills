---
name: ba-strategy-analysis
description: >-
  Thực hiện Phân tích Chiến lược theo BABOK v3 gồm khung 6 khái niệm cốt lõi BACCM (Thay đổi,
  Nhu cầu, Giải pháp, Bên liên quan, Giá trị, Bối cảnh), Phân tích Hiện trạng (6.1), Định nghĩa
  Trạng thái Tương lai (6.2), Business Model Canvas 9 ô, phân tích SWOT 4 góc, Bản đồ Năng lực
  Kinh doanh (CAP-xx), Phân tích Nguyên nhân gốc (5 Tại sao & Xương cá), Đánh giá Mức độ Sẵn sàng
  Doanh nghiệp, Chiến lược Thay đổi (6.4) và Yêu cầu Chuyển đổi (TRN-xx), kiểm định bằng
  scripts/validate_strategy_analysis.py. Kích hoạt khi yêu cầu "phân tích chiến lược", "BACCM",
  "SWOT", "nguyên nhân gốc 5 tại sao xương cá", "business model canvas", "yêu cầu chuyển đổi TRN".
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: \"1.1.0\"
  category: strategy-analysis
  sdlc_phase: phase-0-strategy
---

# Chuyên gia Phân tích Chiến lược, BACCM & Chiến lược Thay đổi (BABOK Chương 2 & 6)

## Mục đích & Bối cảnh
Vận dụng **BABOK® Guide v3 Chương 2 (BACCM™ & Yêu cầu Chuyển đổi)** và **Chương 6 (Tác vụ `6.1`, `6.2`, `6.4`)** để bóc tách đúng nhu cầu kinh doanh và nguyên nhân gốc *trước khi* thiết kế tính năng phần mềm, đồng thời chốt rõ **Yêu cầu Chuyển đổi tạm thời (`TRN-xx`)**.

### Tài nguyên 5 Thành phần đi kèm
- **Mẫu Phân tích Chiến lược:** [templates/strategy-analysis-template.md](./templates/strategy-analysis-template.md)
- **Hướng dẫn BACCM, SWOT, RCA & Readiness:** [references/babok-strategy-baccm-guide.md](./references/babok-strategy-baccm-guide.md)
- **Ví dụ thực tế (eKYC):** [references/worked-example-ekyc-strategy.md](./references/worked-example-ekyc-strategy.md)
- **Cấu hình tĩnh:** [assets/baccm-strategy-config.json](./assets/baccm-strategy-config.json)
- **Script kiểm định:** [scripts/validate_strategy_analysis.py](./scripts/validate_strategy_analysis.py)

### Khi KHÔNG dùng (Định tuyến âm)
- **KHÔNG dùng** để tính toán tài chính ROI/NPV/IRR/TCO hay chấm điểm nhà cung cấp → dùng `ba-business-case-value`.
- **KHÔNG dùng** để lập sổ đăng ký rủi ro `RSK-xx` chi tiết → dùng `ba-risk-analysis`.

## Quy trình thực hiện
1. **Định khung bằng BACCM™ (đủ 6 khái niệm cốt lõi):** Thay đổi, Nhu cầu, Giải pháp, Bên liên quan, Giá trị (hữu hình & vô hình), Bối cảnh.
2. **Phân tích Hiện trạng & Nguyên nhân gốc (6.1, 10.40, 10.46):** Phân tích **5 Tại sao (5 Whys)** / **Biểu đồ Xương cá**, lập đủ 4 góc **SWOT** (`Điểm mạnh`, `Điểm yếu`, `Cơ hội`, `Thách thức`) và bản đồ năng lực `CAP-xx`.
3. **Định nghĩa Tương lai, Mức độ Sẵn sàng Doanh nghiệp & Yêu cầu Chuyển đổi (6.2, 6.4):** Đánh giá sẵn sàng văn hóa/vận hành/kỹ thuật và liệt kê rõ các **Yêu cầu Chuyển đổi (`TRN-xx`)** (đào tạo, chạy song song, chuyển đổi dữ liệu). Tham khảo [references/babok-strategy-baccm-guide.md](./references/babok-strategy-baccm-guide.md) và [references/worked-example-ekyc-strategy.md](./references/worked-example-ekyc-strategy.md).
4. **Kiểm định tự động:**
   ```bash
   python3 ./scripts/validate_strategy_analysis.py <path/to/strategy-analysis.md>
   ```

## Anti-Patterns & Hàng rào bảo vệ
- **TUYỆT ĐỐI KHÔNG nhảy thẳng vào viết FR phần mềm khi chưa phân tích Nguyên nhân gốc (Root Cause).**
- **TUYỆT ĐỐI KHÔNG bỏ quên Yêu cầu Chuyển đổi (`TRN-xx`)** như đào tạo nhân sự vận hành và chạy song song.
- **TUYỆT ĐỐI KHÔNG bỏ qua Đánh giá Mức độ Sẵn sàng Doanh nghiệp (Enterprise Readiness).**

## Đầu ra kỳ vọng
1. Báo cáo Phân tích Chiến lược & Chiến lược Thay đổi đạt chuẩn [scripts/validate_strategy_analysis.py](./scripts/validate_strategy_analysis.py).
2. **Bước tiếp theo:** Chuyển sang `ba-risk-analysis`, `ba-business-case-value` hoặc `ba-brd-writer`.
