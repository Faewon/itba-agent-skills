---
name: ba-planning-governance
description: >-
  Lập Kế hoạch Tiếp cận Phân tích Nghiệp vụ (BA Approach: Dự báo Predictive vs. Thích nghi Adaptive),
  Quản trị BA (Ra quyết định, Kiểm soát thay đổi, Phê duyệt — BABOK 3.3), Quản lý Thông tin BA
  (Truy vết RTM, Thuộc tính, Tái sử dụng — BABOK 3.4), Chỉ số Hiệu suất BA & Bài học Kinh nghiệm
  (BABOK 3.5) và Kiến trúc Yêu cầu (Viewpoints/Views — BABOK 7.4), kiểm định bằng
  scripts/validate_ba_plan.py. Kích hoạt khi yêu cầu "kế hoạch tiếp cận BA", "quản trị BA",
  "quản lý thông tin yêu cầu", "kiến trúc yêu cầu", "tái sử dụng yêu cầu", "chỉ số hiệu suất BA".
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: \"1.1.0\"
  category: planning-governance
  sdlc_phase: phase-0-planning
---

# Chuyên gia Hoạch định, Quản trị BA & Kiến trúc Yêu cầu (BABOK Chương 3 & 7.4)

## Mục đích & Bối cảnh
Triển khai chuẩn **BABOK® Guide v3 Chương 3 (Business Analysis Planning & Monitoring)** và **Tác vụ 7.4 (Define Requirements Architecture)** trước khi bắt đầu khảo sát yêu cầu: chốt phương pháp tiếp cận (**Dự báo / Thích nghi / Kết hợp**), quy trình phê duyệt & kiểm soát thay đổi, cơ chế truy vết & tái sử dụng yêu cầu, và KPI đo lường hiệu suất công việc BA.

### Tài nguyên 5 Thành phần đi kèm
- **Mẫu Kế hoạch BA & Quản trị:** [templates/ba-planning-governance-template.md](./templates/ba-planning-governance-template.md)
- **Hướng dẫn BABOK BAPM & Kiến trúc:** [references/babok-bapm-governance-guide.md](./references/babok-bapm-governance-guide.md)
- **Ví dụ thực tế (eKYC):** [references/worked-example-ekyc-ba-plan.md](./references/worked-example-ekyc-ba-plan.md)
- **Cấu hình tĩnh:** [assets/ba-governance-config.json](./assets/ba-governance-config.json)
- **Script kiểm định:** [scripts/validate_ba_plan.py](./scripts/validate_ba_plan.py)

### Khi KHÔNG dùng (Định tuyến âm)
- **KHÔNG dùng** để lập bảng `Stakeholder Register` 10 cột → dùng `ba-stakeholder-scope`.
- **KHÔNG dùng** để phân tích Hiện trạng/Tương lai, SWOT, BACCM hay `TRN-xx` → dùng `ba-strategy-analysis`.
- **KHÔNG dùng** để đánh giá tác động thay đổi 6 tầng sau khi chốt baseline → dùng `ba-change-request-impact`.

## Quy trình thực hiện

1. **Chốt Phương pháp Tiếp cận BA (BABOK 3.1):** Khai báo rõ **Dự báo (Predictive)**, **Thích nghi (Adaptive)** hoặc **Kết hợp (Hybrid)** kèm mức độ hình thức tài liệu và nhịp bàn giao.
2. **Thiết lập Quản trị BA (BABOK 3.3):** Quy định rõ thẩm quyền ra quyết định, quy trình kiểm soát thay đổi (CCB), nguyên tắc ưu tiên và quy trình ký duyệt.
3. **Quản lý Thông tin BA & Kiến trúc Yêu cầu (BABOK 3.4, 5.2, 7.4):** Quy định 4 loại quan hệ truy vết (`Derive`, `Depends`, `Satisfy`, `Validate`), danh mục thuộc tính yêu cầu, kho tái sử dụng và các góc nhìn kiến trúc (Viewpoints/Views).
4. **Đo lường Hiệu suất BA & Bài học Kinh nghiệm (BABOK 3.5):** Đặt KPI định lượng cho công tác BA và lịch họp rút kinh nghiệm (Lessons Learned). Tham khảo [references/babok-bapm-governance-guide.md](./references/babok-bapm-governance-guide.md) và [references/worked-example-ekyc-ba-plan.md](./references/worked-example-ekyc-ba-plan.md).
5. **Vòng lặp kiểm định tự động:**
   ```bash
   python3 ./scripts/validate_ba_plan.py <path/to/ba-plan.md>
   ```

## Anti-Patterns & Hàng rào bảo vệ
- **TUYỆT ĐỐI KHÔNG khảo sát khi chưa chốt Predictive vs. Adaptive:** Lệch chuẩn hình thức gây lãng phí hoặc trượt kiểm toán.
- **TUYỆT ĐỐI KHÔNG bỏ trống thẩm quyền phê duyệt hoặc thuộc tính/tái sử dụng yêu cầu.**
- **TUYỆT ĐỐI KHÔNG tự bịa mốc thời gian hay tên công cụ chưa chốt:** Gắn nhãn `[CẦN XÁC NHẬN]`.

## Đầu ra kỳ vọng
1. Kế hoạch Hoạch định, Quản trị BA & Kiến trúc Yêu cầu đạt chuẩn [scripts/validate_ba_plan.py](./scripts/validate_ba_plan.py).
2. **Bước tiếp theo:** Chuyển sang `ba-strategy-analysis` và `ba-stakeholder-scope`.
