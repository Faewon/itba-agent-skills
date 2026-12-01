# Ví dụ Thực tế: `ba-spec/MASTER.md` — Mở Tài khoản eKYC Ngân hàng Số

- **Tên dự án:** Ngân hàng Số ABC — Mở tài khoản thanh toán eKYC
- **Lộ trình chọn:** `Track A — Xây mới Sản phẩm / Tính năng`
- **Trạng thái tổng:** `READY_FOR_DEV`
- **Điểm chờ xác nhận (`[CẦN XÁC NHẬN]`):** `0`

## 1. Bảng Theo dõi Tài liệu Qua 6 Cổng Chất lượng

| Cổng | Tài liệu Đầu ra | Skill Chuyên môn | Trạng thái | Kiểm định |
| :-: | :--- | :--- | :---: | :---: |
| `Cổng 1` | `01-stakeholder-scope.md` | `ba-stakeholder-scope` | `DONE` | `PASS` |
| `Cổng 2` | `02-brd.md` & `process.drawio` | `ba-brd-writer`, `ba-bpmn-architect` | `DONE` | `PASS` |
| `Cổng 3` | `03-srs.md`, `use-cases.md`, `lifecycle.puml` | `ba-srs-writer`, `ba-usecase-spec`, `ba-uml-state-activity` | `DONE` | `PASS` |
| `Cổng 4` | `screen-ui.md`, `wireframe.html`, `rbac.md`, `erd.puml`, `api-sequence.puml` | `ba-screen-ui-spec`, `ba-wireframe-prototype`, `ba-rbac-audit-spec`, `ba-erd-data-model`, `ba-api-integration-spec` | `DONE` | `PASS` |
| `Cổng 5` | `reconciliation-report.md` | `ba-sql-analytics-report` | `DONE` | `PASS` |
| `Cổng 6` | `spec-audit.md` & `uat-cases.md` | `ba-spec-reviewer`, `ba-uat-test-suite` | `DONE` | `PASS` |

## 2. Câu hỏi Mở & Hành động Tiếp theo
- **Điểm `[CẦN XÁC NHẬN]` còn treo:** Không còn (`0` điểm nghẽn).
- **Hành động kế tiếp:** Xuất bộ hồ sơ `.docx` + `.xlsx` bằng `scripts/export_office.py` để bàn giao khởi động Sprint 1.
