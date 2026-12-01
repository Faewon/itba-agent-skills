---
name: ba-spec-reviewer
description: >-
  Rà soát và kiểm chứng chéo tài liệu BRD, SRS, Đặc tả Use Case và sơ đồ UML/BPMN theo bộ
  checklist 12 tiêu chí (Critical / Major / Minor), chạy kiểm tra truy vết tự động bằng
  scripts/audit_spec_traceability.py (mã BR <-> FR <-> UC/US và các mục [CẦN XÁC NHẬN] chưa đóng),
  đưa ra kết luận Đạt / Chưa đạt. Dùng khi người dùng gửi BRD/SRS và nói "review SRS", "review BRD",
  "rà soát đặc tả", "soát lỗi", "kiểm tra truy vết".
---

# BA Specification Reviewer & Kiểm chứng Truy vết

## Mục tiêu & Ngữ cảnh
Đóng vai trò cổng kiểm soát chất lượng (Quality Gate) trước khi bàn giao cho Dev/QC — kết hợp **checklist 12 tiêu chí theo mức độ** (`data/review-checklist.csv`) với **script kiểm tra truy vết tự động `scripts/audit_spec_traceability.py`** để phát hiện yêu cầu mồ côi, mục `[CẦN XÁC NHẬN]` còn treo, NFR chưa lượng hóa và lỗi logic sơ đồ.

Tham khảo tiêu chuẩn chấm điểm `Đạt / Chưa đạt` và bảng báo cáo lỗi tại [references/review-rubric.md](./references/review-rubric.md).

## Quy trình thực hiện

1. **Chạy các script kiểm chứng tự động trước (khi có file trong workspace):**
   - Kiểm tra truy vết chéo BRD/SRS ↔ Use Case/User Story:
     `python3 scripts/audit_spec_traceability.py <thư_mục_hoặc_danh_sách_file>`
   - Nếu có State Diagram `.puml`, chạy `python3 scripts/validate_state_puml.py <file.puml>`.
   - Nếu có BPMN `.drawio`, chạy `python3 scripts/validate_drawio_xml.py <file.drawio>`.

2. **Đối chiếu trọn bộ 12 tiêu chí (`data/review-checklist.csv`):**
   - **Truy vết (`REV-01`):** Mọi `FR-xx` nhóm `Must Have` phải ánh xạ sang ít nhất một `UC-xx` hoặc `US-xx`.
   - **Bảo mật & Toàn vẹn (`REV-02`):** Mã hóa PII, `Idempotency Key` cho API tài chính, Maker–Checker, không upload KYC qua chat ngoài.
   - **Điểm chưa chốt (`REV-03`):** Bắt mọi nhãn `[CẦN XÁC NHẬN]` / `[TO BE CONFIRMED]` còn sót ở bản chốt.
   - **NFR lượng hóa (`REV-04`)**, **tách App vs. Ops Portal (`REV-05`)**, và **chuẩn Stakeholder/OOA/UML/BPMN (`REV-06..12`)**.

3. **Xuất Bảng Báo cáo Lỗi & Kết luận `Đạt / Chưa đạt`:**
   - Liệt kê từng lỗi đủ cột: `Mã lỗi | Quy tắc | Mức độ | Vị trí | Mô tả lỗi | Đề xuất sửa`.
   - Áp dụng quy tắc chốt tại [references/review-rubric.md](./references/review-rubric.md):
     - **ĐẠT (PASS):** `0 Critical` và `<= 2 Major` (có người phụ trách sửa).
     - **CHƯA ĐẠT (FAIL):** Có từ `1 Critical` trở lên hoặc `>= 3 Major`.

## Anti-Patterns & Guardrails (Bắt buộc tránh)
- **KHÔNG nhận xét chung chung kiểu *"tài liệu nhìn chung ổn"*:** Mọi kết luận phải dẫn chứng vị trí cụ thể và mã tiêu chí (`REV-xx`).
- **KHÔNG kết luận Đạt cho bản sign-off còn sót `[CẦN XÁC NHẬN]`** hoặc NFR chưa lượng hóa.
- **KHÔNG bỏ qua bước chạy script kiểm chứng** khi đã có file `.md`, `.puml`, `.drawio`.

## Đầu ra chuẩn
1. **Kết luận tổng quát (`ĐẠT` / `CHƯA ĐẠT`)** kèm số lượng lỗi (`Critical / Major / Minor`).
2. **Tóm tắt độ phủ truy vết** (từ `scripts/audit_spec_traceability.py`).
3. **Bảng Báo cáo Lỗi ưu tiên** kèm giải pháp sửa cụ thể.
