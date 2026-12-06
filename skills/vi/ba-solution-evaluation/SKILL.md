---
name: ba-solution-evaluation
description: >-
  Kích hoạt khi yêu cầu "đánh giá giải pháp sau go-live", "thẻ điểm cân bằng balanced
  scorecard", "giới hạn giải pháp SLIM", "giới hạn doanh nghiệp ELIM", "đánh giá hiện thực hóa
  giá trị". Thực hiện Đánh giá Giải pháp sau Go-Live theo trọn bộ 5 tác vụ BABOK v3 Chương 8: Đo
  lường Hiệu suất (8.1), Phân tích Chỉ số (8.2), Đánh giá Giới hạn Giải pháp (8.3: SLIM-xx),
  Đánh giá Giới hạn Doanh nghiệp (8.4: ELIM-xx về văn hóa, tổ chức & vận hành) và Khuyến nghị
  Hành động gia tăng giá trị (8.5: Tối ưu, Thay đổi tổ chức, Loại bỏ lãng phí hoặc Ngừng vận
  hành tuân thủ nguyên tắc Chi phí chìm Sunk Cost) trên Thẻ Điểm Cân bằng 4 chiều (10.3), kiểm
  định bằng scripts/validate_solution_eval.py.
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: "1.1.0"
  category: solution-evaluation
  sdlc_phase: phase-8-post-launch
---

# Chuyên gia Đánh giá Giải pháp & Hiện thực hóa Giá trị (BABOK Chương 8)

## Mục đích & Bối cảnh
Triển khai đầy đủ **5 Tác vụ BABOK® Guide v3 Chương 8 (`8.1`–`8.5`)** sau khi triển khai thực tế: đo lường thực tế so với mục tiêu trên **Thẻ Điểm Cân bằng 4 chiều (`10.3`)**, tách biệt rạch ròi **Giới hạn Giải pháp nội tại (`SLIM-xx`)** với **Giới hạn Doanh nghiệp bên ngoài (`ELIM-xx`)**, và đề xuất hành động tối ưu giá trị không bị chi phối bởi **Chi phí chìm (Sunk Cost)**.

### Tài nguyên 5 Thành phần đi kèm
- **Mẫu Báo cáo Đánh giá Giải pháp:** [templates/solution-evaluation-template.md](./templates/solution-evaluation-template.md)
- **Hướng dẫn BABOK Chương 8 & Balanced Scorecard:** [references/babok-solution-evaluation-guide.md](./references/babok-solution-evaluation-guide.md)
- **Ví dụ thực tế (eKYC 90 ngày sau Go-Live):** [references/worked-example-ekyc-postlaunch-eval.md](./references/worked-example-ekyc-postlaunch-eval.md)
- **Cấu hình Thẻ Điểm Cân bằng:** [assets/balanced-scorecard-config.json](./assets/balanced-scorecard-config.json)
- **Script kiểm định:** [scripts/validate_solution_eval.py](./scripts/validate_solution_eval.py)

### Khi KHÔNG dùng (Định tuyến âm)
- **KHÔNG dùng** để kiểm thử nghiệm thu UAT trước Go-Live → dùng `ba-uat-test-suite`.
- **KHÔNG dùng** để lập Business Case xin ngân sách trước khi xây dựng → dùng `ba-business-case-value`.

## Quy trình thực hiện
1. **Đo lường & Phân tích trên Thẻ Điểm Cân bằng 4 chiều (8.1, 8.2, 10.3):** Tài chính, Khách hàng, Quy trình nội bộ, Học hỏi & Phát triển (Mục tiêu vs. Thực tế & Chênh lệch).
2. **Đánh giá Giới hạn Giải pháp (`SLIM-xx` — 8.3):** Lỗi phần mềm, nghẽn hiệu năng, trải nghiệm UX.
3. **Đánh giá Giới hạn Doanh nghiệp (`ELIM-xx` — 8.4):** Văn hóa, cơ chế thưởng KPI lệch hướng, cấu trúc phòng ban, quy trình vận hành.
4. **Khuyến nghị Hành động gia tăng giá trị (8.5):** Loại bỏ thiên kiến **Chi phí chìm (Sunk Cost)** khi chọn Tối ưu, Thay đổi tổ chức hoặc Ngừng vận hành giải pháp cũ. Tham khảo [references/babok-solution-evaluation-guide.md](./references/babok-solution-evaluation-guide.md) và [references/worked-example-ekyc-postlaunch-eval.md](./references/worked-example-ekyc-postlaunch-eval.md).
5. **Kiểm định tự động:**
   ```bash
   python3 ./scripts/validate_solution_eval.py <path/to/solution-evaluation.md>
   ```

## Anti-Patterns & Hàng rào bảo vệ
- **TUYỆT ĐỐI KHÔNG chỉ đổ lỗi cho phần mềm mà bỏ qua Giới hạn Doanh nghiệp (`ELIM-xx`).**
- **TUYỆT ĐỐI KHÔNG mắc bẫy Chi phí chìm (Sunk Cost)** để tiếp tục rót vốn vào giải pháp không sinh giá trị.
- **TUYỆT ĐỐI KHÔNG thiếu bất kỳ chiều nào trong 4 chiều Thẻ Điểm Cân bằng.**

## Đầu ra kỳ vọng
1. Báo cáo Đánh giá Giải pháp sau Go-Live đạt chuẩn [scripts/validate_solution_eval.py](./scripts/validate_solution_eval.py).
2. **Bước tiếp theo:** Đẩy khuyến nghị cải tiến được duyệt sang `ba-change-request-impact` hoặc chu kỳ `ba-strategy-analysis` tiếp theo.
