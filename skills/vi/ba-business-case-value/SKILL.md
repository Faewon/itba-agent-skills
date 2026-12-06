---
name: ba-business-case-value
description: >-
  Kích hoạt khi yêu cầu "business case", "phân tích tài chính ROI NPV IRR", "tự xây hay mua
  build vs buy", "so sánh phương án giải pháp", "đánh giá nhà cung cấp RFP". Lập Hồ sơ Kinh
  doanh (Business Case), Phân tích Phương án Thiết kế (BABOK 7.5: Tự xây dựng Create vs. Mua
  COTS Purchase vs. Kết hợp Hybrid & Phân bổ yêu cầu), Phân tích Tài chính (BABOK 7.6 & 10.20:
  ROI, NPV, IRR, Thời gian hoàn vốn Payback, TCO), Ma trận Quyết định có Trọng số (10.16), Ước
  lượng (10.19) và Đánh giá Nhà cung cấp RFP (10.49), kiểm định bằng
  scripts/validate_business_case.py.
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: "1.1.0"
  category: strategy-analysis
  sdlc_phase: phase-2-analysis
---

# Chuyên gia Business Case, Phương án Thiết kế & Giá trị Tài chính (BABOK 7.5–7.6)

## Mục đích & Bối cảnh
Triển khai **BABOK® Guide v3 Tác vụ 7.5 (Define Design Options)** & **7.6 (Analyze Potential Value & Recommend Solution)** cùng các kỹ thuật **Business Cases (`10.7`)**, **Decision Analysis (`10.16`)**, **Financial Analysis (`10.20`)** và **Vendor Assessment (`10.49`)** để so sánh khách quan các phương án Build vs. Buy vs. Hybrid bằng số liệu tài chính và bảng điểm trọng số.

### Tài nguyên 5 Thành phần đi kèm
- **Mẫu Business Case & Phương án:** [templates/business-case-options-template.md](./templates/business-case-options-template.md)
- **Hướng dẫn Công thức Tài chính & RFP:** [references/babok-financial-options-guide.md](./references/babok-financial-options-guide.md)
- **Ví dụ thực tế (eKYC):** [references/worked-example-ekyc-business-case.md](./references/worked-example-ekyc-business-case.md)
- **Cấu hình công thức tĩnh:** [assets/financial-formulas-config.json](./assets/financial-formulas-config.json)
- **Script kiểm định:** [scripts/validate_business_case.py](./scripts/validate_business_case.py)

### Khi KHÔNG dùng (Định tuyến âm)
- **KHÔNG dùng** để phân tích Hiện trạng/SWOT/BACCM → dùng `ba-strategy-analysis`.
- **KHÔNG dùng** để đánh giá hiệu quả giải pháp sau Go-Live → dùng `ba-solution-evaluation`.

## Quy trình thực hiện
1. **Định nghĩa `>= 2` Phương án Thiết kế + Mốc Không làm gì (`OPT-00`):** So sánh Tự xây dựng (Create), Mua sẵn (Purchase/COTS) và Kết hợp (Hybrid).
2. **Tính toán Tài chính đầy đủ (BABOK 10.20):** Trình bày minh bạch **TCO**, **ROI**, **NPV**, **IRR** và **Thời gian hoàn vốn (Payback Period)**.
3. **Ma trận Quyết định có Trọng số & Đánh giá Nhà cung cấp (10.16 & 10.49):** Tổng trọng số các tiêu chí phải bằng chính xác **`100%`**.
4. **Đưa ra Khuyến nghị Giải pháp rõ ràng:** Tham khảo [references/babok-financial-options-guide.md](./references/babok-financial-options-guide.md) và [references/worked-example-ekyc-business-case.md](./references/worked-example-ekyc-business-case.md).
5. **Kiểm định tự động:**
   ```bash
   python3 ./scripts/validate_business_case.py <path/to/business-case.md>
   ```

## Anti-Patterns & Hàng rào bảo vệ
- **TUYỆT ĐỐI KHÔNG chỉ trình bày 1 phương án duy nhất:** Phải đối chiếu tối thiểu 2 phương án khả thi với mốc Không làm gì (`OPT-00`).
- **TUYỆT ĐỐI KHÔNG để tổng trọng số Ma trận Quyết định lệch khỏi `100%`.**
- **TUYỆT ĐỐI KHÔNG bịa báo giá nhà cung cấp hoặc tỷ suất chiết khấu:** Ghi rõ `[CẦN XÁC NHẬN]` nếu chưa có số liệu chính thức.

## Đầu ra kỳ vọng
1. Hồ sơ Business Case & Phân tích Phương án đạt chuẩn [scripts/validate_business_case.py](./scripts/validate_business_case.py).
2. **Bước tiếp theo:** Chuyển sang `ba-brd-writer` và `ba-srs-writer` cho phương án được duyệt.
