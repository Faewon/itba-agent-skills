# ITBA Methodology, ID Conventions & Quality Gates

Tài liệu quy chuẩn nội bộ áp dụng đồng nhất cho toàn bộ 9 skills trong `itba-agent-skills`, đảm bảo tài liệu đầu ra giữa các giai đoạn có thể **truy vết 2 chiều (Traceability)** và kiểm chứng tự động.

---

## 1. Quy ước đặt mã định danh (Standard ID Conventions)

| Tiền tố | Ý nghĩa | Ví dụ | Sinh ra ở Skill |
| :---: | :--- | :--- | :--- |
| `OBJ-xx` | Mục tiêu kinh doanh (Business Objective) | `OBJ-01` | `ba-brd-writer` |
| `DEC-xx` | Quyết định đã chốt trong buổi họp | `DEC-01` | `ba-meeting-minutes` |
| `OQ-xx` | Câu hỏi mở / Điểm cần xác nhận | `OQ-01` | Mọi skill |
| `BR-xx` | Luật nghiệp vụ (Business Rule) | `BR-01` | `ba-brd-writer` |
| `FR-xx` | Yêu cầu chức năng (Functional Requirement) | `FR-01` | `ba-brd-writer` |
| `NFR-xx` | Yêu cầu phi chức năng (Non-Functional Requirement) | `NFR-01` | `ba-brd-writer` |
| `GAP-xx` | Khoảng cách hiện trạng – mục tiêu | `GAP-01` | `ba-gap-ooa` |
| `UC-xx` | Ca sử dụng (Use Case) | `UC-01` | `ba-usecase-spec` |
| `US-xx` | User Story | `US-01` | `ba-user-story` |

---

## 2. Quality Gates giữa các giai đoạn

1. **Gate 1 (Discovery → Analysis):**
   - Đã có danh sách Stakeholder phân nhóm Power–Interest và tách rõ **In-Scope / Out-of-Scope**.
   - Các điểm chưa chốt trong buổi họp đã tách riêng thành `OQ-xx`, không trộn vào quyết định `DEC-xx`.
2. **Gate 2 (Analysis → Modeling):**
   - Mọi `FR-xx` đã gán rõ phân hệ (`App` vs. `Ops Portal`) và mức ưu tiên **MoSCoW**.
   - Mọi `NFR-xx` đã được lượng hóa bằng chỉ số kiểm thử được (`CCU`, `< Xs`, `SLA %`, `Idempotency Key`, chuẩn mã hóa).
   - Bảng OOA không nhầm lẫn giữa `Actor` (tác nhân bên ngoài) và `Object` (đối tượng dữ liệu/nghiệp vụ trong hệ thống).
3. **Gate 3 (Modeling → Review & Handover):**
   - State Diagram không có trạng thái cụt (*dead-end*) hoặc trạng thái không tới được (*unreachable*).
   - Use Case Specification phân biệt rõ `Pre-condition` vs. `Trigger`, `Alternate Flow` vs. `Exception Flow`.
   - 100% `FR-xx` thuộc nhóm `Must Have` phải được ánh xạ sang ít nhất một `UC-xx` hoặc `US-xx`.

---

## 3. Quy tắc chống AI tự bịa thông tin
- Khi thiếu dữ liệu thực tế (tên người, deadline, hạn mức, SLA, chính sách phí), **bắt buộc ghi `[CẦN XÁC NHẬN]`** thay vì tự điền số giả định.
- Mọi giả định bắt buộc phải đưa ra để tiếp tục phân tích phải được liệt kê tường minh trong mục **Giả định (Assumptions)** để khách hàng xác nhận.
