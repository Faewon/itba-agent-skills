# 3 Lộ trình Điều phối ITBA & Tiêu chí Qua 6 Cổng Chất lượng

## 1. Chọn Lộ trình Phù hợp

| Lộ trình | Bối cảnh áp dụng | Chuỗi Skill Bắt buộc |
| :--- | :--- | :--- |
| **Track A — Xây mới Sản phẩm / Tính năng** | Ứng dụng ngân hàng số, phân hệ SaaS, nền tảng đặt lịch mới | `ba-stakeholder-scope` → `ba-elicitation-plan` → `ba-brd-writer` → `ba-bpmn-architect` → `ba-srs-writer` → `ba-usecase-spec` → `ba-uml-state-activity` → `ba-screen-ui-spec` → `ba-wireframe-prototype` → `ba-rbac-audit-spec` → `ba-erd-data-model` → `ba-api-integration-spec` → `ba-spec-reviewer` → `ba-uat-test-suite` |
| **Track B — Chuyển đổi Hệ thống Lõi & Cutover** | Thay thế Core DB, ERP hoặc sổ cái yêu cầu sai số tài chính `0.00` | `ba-stakeholder-scope` → `ba-gap-ooa` → `ba-erd-data-model` → `ba-data-migration-cutover` → `ba-sql-analytics-report` → `ba-uat-test-suite` → `ba-spec-reviewer` |
| **Track C — Yêu cầu Thay đổi Sau Baseline** | Điều chỉnh nghiệp vụ sau khi bản `v1.0` đã ký duyệt | `ba-change-request-impact` → nâng version các đặc tả bị ảnh hưởng → `ba-spec-reviewer` |

---

## 2. Tiêu chí Đóng Cổng Bắt buộc

- **Cổng 1:** Stakeholder Register đủ 10 cột (`Người thực thi` = đội dự án), tách rõ In/Out Scope App vs. Ops Portal.
- **Cổng 2:** `BRD` đủ `OBJ/BR/FR/NFR`, `Must <= 70%`, NFR lượng hóa, log phản biện bảo mật, BPMN `.drawio` hợp lệ.
- **Cổng 3:** `SRS` ánh xạ `FR -> SYS` & đặc tả `CRON-xx`; State Diagram pass `validate_state_puml.py`; `UC-xx`/`US-xx` phủ 100% `Must` `FR-xx`.
- **Cổng 4:** `SCR-xx` đủ 5 trạng thái UI (+ wireframe HTML tương tác); RBAC `0` xung đột 4 mắt; ERD pass `validate_erd_puml.py`; API Sequence pass `validate_sequence_puml.py`.
- **Cổng 5:** SQL đạt chuẩn linter; Migration đảm bảo sai số `0.00` & có kế hoạch Rollback định giờ.
- **Cổng 6:** `ba-spec-reviewer` kết luận `ĐẠT` (`0 Critical`); UAT phủ 100% `FR-xx -> TC-xx`; `0` nhãn `[CẦN XÁC NHẬN]` còn treo.
