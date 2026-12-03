---
name: ba-spec-reviewer
description: >-
  Rà soát chất lượng và kiểm chứng truy vết chéo toàn diện bộ tài liệu BRD, SRS, Đặc tả Use Case,
  User Story, ERD, API/Sequence, UI/RBAC, sơ đồ UML/BPMN và độ phủ UAT theo bộ 16 quy tắc phân hạng
  mức độ nghiêm trọng (REV-01..REV-16), ra phán quyết ĐẠT/CHƯA ĐẠT tường minh. Kích hoạt khi người
  dùng nói "review SRS", "review BRD", "rà soát đặc tả", "soát lỗi tài liệu", "audit spec", hoặc
  "kiểm tra truy vết".
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: \"1.1.0\"
  category: quality-governance
  sdlc_phase: phase-6-qa-governance
---

# BA Specification Reviewer & Kiểm chứng Truy vết Đa Tài liệu

## Mục tiêu & Ngữ cảnh
Đóng vai trò Cổng Kiểm soát Chất lượng (Senior ITBA Quality Gate) trước khi bàn giao sang đội Phát triển hoặc trình ký nghiệm thu — kết hợp **bộ 16 quy tắc soát lỗi độc lập (`REV-01`..`REV-16`)** với công cụ kiểm chứng truy vết tự động ([scripts/audit_spec_traceability.py](./scripts/audit_spec_traceability.py)) để bắt trọn các yêu cầu `FR-xx` mồ côi, liên kết `BR-xx` gãy, nhãn `[CẦN XÁC NHẬN]` còn treo, NFR cảm tính, lỗ hổng `Idempotency-Key`/PII và lỗi thiết kế ERD, API, RBAC, UML/BPMN.

## Tài nguyên Đi kèm (Chuẩn 5 Thành phần Độc lập)
- **Bộ tiêu chuẩn 16 quy tắc:** [references/review-rubric.md](./references/review-rubric.md) — Định nghĩa mức độ lỗi (`Critical / Major / Minor`), ngưỡng phán quyết `ĐẠT / CHƯA ĐẠT` và bảng kiểm độc lập `REV-01`..`REV-16` bao phủ BRD/SRS, UC/US, State/Activity/BPMN, ERD, API/Sequence, Screen/RBAC và UAT.
- **Mẫu Báo cáo Review:** [templates/review-report-template.md](./templates/review-report-template.md) — Khung Báo cáo Kết luận (`PASS / FAIL`), bảng đếm lỗi, bảng tóm tắt truy vết và danh mục lỗi xếp theo mức độ nghiêm trọng (`REV-xx`).
- **Script kiểm chứng truy vết:** [scripts/audit_spec_traceability.py](./scripts/audit_spec_traceability.py) — Quét tự động chuỗi liên kết `BR-xx` ↔ `FR-xx` ↔ `UC-xx`/`US-xx`/`TC-xx` và đếm nhãn `[CẦN XÁC NHẬN]` / `[TO BE CONFIRMED]`.

## Khi nào KHÔNG dùng (Negative Routing)
- **Viết mới trọn bộ kịch bản kiểm thử nghiệm thu UAT (`TC-xx`), bước test chi tiết và bộ dữ liệu kiểm thử** → dùng `ba-uat-test-suite` (`ba-spec-reviewer` rà soát chất lượng đặc tả và kiểm tra độ phủ truy vết `TC-xx` thay vì sinh mới bộ test case).
- **Soạn mới tài liệu BRD hoặc SRS từ biên bản họp khảo sát** → dùng `ba-brd-writer` / `ba-srs-writer`.
- **Viết mới Đặc tả Use Case 13 trường (`UC-xx`) hoặc Backlog User Story (`US-xx`)** → dùng `ba-usecase-spec` hoặc `ba-user-story`.
- **Thiết kế mới sơ đồ State/Activity, mô hình dữ liệu ERD hoặc đặc tả tích hợp API** → dùng `ba-uml-state-activity`, `ba-erd-data-model` hoặc `ba-api-integration-spec`.

## Quy trình thực hiện

1. **Chạy Script Kiểm chứng Truy vết Tự động Trước tiên (Khi có file Markdown):**
   - Thực thi công cụ quét truy vết chéo ngay trên thư mục hoặc tập file đặc tả:
     ```bash
     python3 ./scripts/audit_spec_traceability.py <thu_muc_hoac_danh_sach_file_md...>
     ```
   - Truyền thêm cờ `--require-tc` khi kiểm định cổng sẵn sàng UAT (bắt buộc mọi `FR-xx` phải có `TC-xx`), hoặc `--allow-tbc` nếu chỉ rà soát bản nháp giai đoạn đầu.
   - Nếu bộ hồ sơ có kèm State Diagram (`.puml`) hoặc sơ đồ BPMN (`.drawio`), kiểm tra chặt lỗi trạng thái cụt (`REV-09`) và lỗi vẽ Sequence Flow cắt ngang Pool (`REV-11`) — đồng thời kết hợp chạy validator của `ba-uml-state-activity` / `ba-bpmn-architect` nếu có sẵn.

2. **Đối chiếu Toàn diện theo 16 Quy tắc Chuẩn (`REV-01`..`REV-16`):**
   - **Quản trị & An toàn Cốt lõi (`REV-01..REV-06`):** Truy vết hai chiều (`BR` ↔ `FR` ↔ `UC/US`), mã hóa PII + `Idempotency-Key` tài chính + Maker–Checker, đóng sạch `[CẦN XÁC NHẬN]` ở bản ký duyệt, lượng hóa `NFR-xx`, tách bạch phạm vi App vs. Ops Portal và chuẩn ma trận RACI.
   - **Mô hình Hành vi & Quy trình (`REV-07..REV-12`):** Phân biệt `Trigger` vs `Pre-Condition` và nhánh `4a` vs `E1` trong Use Case, chất lượng INVEST/BDD `Giả sử/Khi/Thì` của User Story, đồ thị trạng thái không cụt, Swimlane Activity cân xứng, chuẩn BPMN 2.0 và nhất quán thuật ngữ miền nghiệp vụ.
   - **Dữ liệu, API, Giao diện & UAT (`REV-13..REV-16`):** Khóa PK/FK, cột audit và nhãn PII trên ERD (`REV-13`), bảng mã lỗi API và nhánh lỗi Sequence Diagram (`REV-14`), đủ 5 trạng thái màn hình + bảng phân quyền RBAC (`REV-15`), và độ phủ `TC-xx` UAT (`REV-16`).

3. **Xuất Báo cáo Lỗi Phân hạng & Phán quyết `ĐẠT / CHƯA ĐẠT`:**
   - Trình bày báo cáo theo đúng cấu trúc [templates/review-report-template.md](./templates/review-report-template.md).
   - Áp dụng nghiêm ngặt quy tắc chốt cổng tại [references/review-rubric.md](./references/review-rubric.md):
     - **ĐẠT (`PASS`):** `0 Critical` **VÀ** `<= 2 Major` (có gắn người phụ trách và hạn xử lý rõ ràng).
     - **CHƯA ĐẠT (`FAIL`):** Có từ `1 Critical` trở lên **HOẶC** `>= 3 Major`.

- **Cấu hình / Schema tĩnh (`assets/`):** [review-rubric-config.json](./assets/review-rubric-config.json) — Cấu hình ngưỡng PASS/FAIL & phân loại mức độ lỗi kiểm toán đặc tả.

## Anti-Patterns & Rào chắn Nghiệp vụ
- **KHÔNG nhận xét chung chung kiểu *"tài liệu nhìn chung đầy đủ"*:** Mọi phát hiện phải chỉ đích danh tên file, mục/dòng và mã quy tắc (`REV-01`..`REV-16`).
- **KHÔNG kết luận `ĐẠT (PASS)` cho bản trình ký còn sót nhãn `[CẦN XÁC NHẬN]`**, còn yêu cầu Must-Have `FR-xx` mồ côi hoặc NFR chưa lượng hóa bằng con số.
- **KHÔNG tự ý bịa thông số chính sách nghiệp vụ khi viết đề xuất sửa lỗi:** Chỉ đề xuất cấu trúc kỹ thuật/nghiệp vụ chuẩn và gắn nhãn `[CẦN XÁC NHẬN]` cho những ngưỡng chính sách cần PO/Tuân thủ quyết định.
- **KHÔNG bỏ qua bước chạy `./scripts/audit_spec_traceability.py`** khi trong workspace đã có các file đặc tả `.md`.

## Đầu ra chuẩn
1. **Kết luận Tổng quát (`ĐẠT (PASS)` / `CHƯA ĐẠT (FAIL)`)** kèm thống kê `Critical / Major / Minor` theo mẫu [templates/review-report-template.md](./templates/review-report-template.md).
2. **Bảng Tóm tắt Độ phủ Truy vết** trích xuất từ [scripts/audit_spec_traceability.py](./scripts/audit_spec_traceability.py).
3. **Danh mục Lỗi Ưu tiên (`REV-xx`)** kèm hướng khắc phục cụ thể và checklist tái thẩm định.
