---
name: ba-decision-rules-model
description: >-
  Mô hình hóa luật nghiệp vụ và quyết định vận hành lặp lại theo BABOK v3 gồm Phân tích Luật
  Nghiệp vụ (10.9: Luật Định nghĩa vs. Luật Hành vi), Mô hình hóa Quyết định DMN (10.17: Bảng
  Quyết định kèm Chính sách khớp Hit Policy Unique/First/Priority/Collect), Mô hình Khái niệm
  (10.11) và Sơ đồ Luồng Dữ liệu DFD (10.13), kiểm định bằng scripts/validate_decision_rules.py.
  Kích hoạt khi yêu cầu "bảng quyết định DMN", "mô hình hóa quyết định", "phân tích luật nghiệp vụ",
  "luật định nghĩa và luật hành vi", "sơ đồ luồng dữ liệu DFD", "mô hình khái niệm".
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: \"1.1.0\"
  category: business-analysis
  sdlc_phase: phase-3-functional-spec
---

# Chuyên gia Mô hình hóa Quyết định (DMN), Luật Nghiệp vụ, Concept Model & DFD

## Mục đích & Bối cảnh
Triển khai 4 kỹ thuật mô hình hóa chuẩn **BABOK® Guide v3 Chương 10**: **Phân tích Luật Nghiệp vụ (`10.9`)**, **Bảng Quyết định DMN (`10.17`)**, **Mô hình Khái niệm (`10.11`)** và **Sơ đồ Luồng Dữ liệu DFD (`10.13`)** giúp loại bỏ hoàn toàn sự mơ hồ trong các quy tắc chấm điểm, phân luồng phê duyệt và tính phí phức tạp.

### Tài nguyên 5 Thành phần đi kèm
- **Mẫu Luật, DMN & DFD:** [templates/decision-rules-model-template.md](./templates/decision-rules-model-template.md)
- **Hướng dẫn DMN, Luật & DFD:** [references/babok-dmn-rules-dfd-guide.md](./references/babok-dmn-rules-dfd-guide.md)
- **Ví dụ thực tế (DMN eKYC):** [references/worked-example-credit-dmn.md](./references/worked-example-credit-dmn.md)
- **Cấu hình Hit Policy tĩnh:** [assets/dmn-hit-policies.json](./assets/dmn-hit-policies.json)
- **Script kiểm định:** [scripts/validate_decision_rules.py](./scripts/validate_decision_rules.py)

### Khi KHÔNG dùng (Định tuyến âm)
- **KHÔNG dùng** để vẽ quy trình BPMN 2.0 `.drawio` → dùng `ba-bpmn-architect`.
- **KHÔNG dùng** để thiết kế bảng CSDL ERD 3NF → dùng `ba-erd-data-model`.

## Quy trình thực hiện
1. **Phân loại Luật Nghiệp vụ (`BR-xx`) thành Luật Định nghĩa vs. Luật Hành vi (BABOK 10.9).**
2. **Xây dựng Bảng Quyết định DMN (`DMN-xx`) kèm Hit Policy (BABOK 10.17):** Khai báo rõ `Unique / First / Priority / Any / Collect / Rule Order`, tách rạch ròi cột Đầu vào (Input) và Đầu ra (Output).
3. **Bổ sung Sơ đồ Luồng Dữ liệu DFD (Tác nhân ngoài, Tiến trình, Kho dữ liệu, Luồng dữ liệu) hoặc Mô hình Khái niệm:** Tham khảo [references/babok-dmn-rules-dfd-guide.md](./references/babok-dmn-rules-dfd-guide.md) và [references/worked-example-credit-dmn.md](./references/worked-example-credit-dmn.md).
4. **Kiểm định tự động:**
   ```bash
   python3 ./scripts/validate_decision_rules.py <path/to/decision-rules.md>
   ```

## Anti-Patterns & Hàng rào bảo vệ
- **TUYỆT ĐỐI KHÔNG chôn logic nhiều điều kiện trong đoạn văn xuôi thay vì dùng Bảng Quyết định DMN.**
- **TUYỆT ĐỐI KHÔNG thiếu Chính sách khớp (Hit Policy) cho Bảng DMN.**
- **TUYỆT ĐỐI KHÔNG nối Luồng dữ liệu DFD trực tiếp giữa hai Tác nhân ngoài hoặc hai Kho dữ liệu mà không qua Tiến trình.**

## Đầu ra kỳ vọng
1. Đặc tả Luật Nghiệp vụ, Bảng DMN & DFD/Concept Model đạt chuẩn [scripts/validate_decision_rules.py](./scripts/validate_decision_rules.py).
2. **Bước tiếp theo:** Chuyển bảng DMN sang `ba-srs-writer` và `ba-uat-test-suite`.
