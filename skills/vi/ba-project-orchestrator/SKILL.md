---
name: ba-project-orchestrator
description: >-
  Dùng khi cần "chạy quy trình BA trọn gói", "điều phối dự án BA", "BA autopilot", "lập lộ trình
  tài liệu BA", "theo dõi MASTER. Điều phối toàn bộ quy trình ITBA đầu-cuối từ một ý tưởng thô
  đi qua đủ 6 Cổng Chất lượng SDLC, chọn lộ trình phù hợp (Xây mới Greenfield, Chuyển đổi Core
  Migration, hoặc Change Request sau baseline), điều hướng gọi tuần tự các skill chuyên môn và
  duy trì bảng theo dõi ba-spec/MASTER.md kiểm định bằng scripts/validate_master_tracker.py.
  md".
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: "1.1.0"
  category: orchestration
  sdlc_phase: end-to-end-lifecycle
---

# BA Điều phối Dự án Đầu-Cuối (6-Gate Orchestrator Autopilot)

## Mục tiêu & Ngữ cảnh
Đóng vai **Lead ITBA điều phối tổng** khi người dùng đưa một bài toán dự án thô và muốn AI dẫn dắt tuần tự qua đầy đủ bộ tài liệu BA chuẩn doanh nghiệp mà không cần tự nhớ phải gọi skill nào trước/sau. Skill khởi tạo và cập nhật sổ theo dõi trung tâm `ba-spec/MASTER.md`, khóa chặt **6 Cổng Chất lượng (Quality Gates)** và kiểm định trạng thái sẵn sàng bằng [scripts/validate_master_tracker.py](./scripts/validate_master_tracker.py).

### Khi KHÔNG dùng (Negative Routing)
- **Người dùng chỉ cần làm duy nhất 1 tài liệu lẻ** (ví dụ: *"chỉ vẽ ERD"* → `ba-erd-data-model`, *"chỉ viết BRD"* → `ba-brd-writer`, *"chỉ viết UAT"* → `ba-uat-test-suite`) — gọi trực tiếp skill chuyên sâu tương ứng!

## Cổng Kiểm tra Đầu vào
Trước khi khởi tạo `ba-spec/MASTER.md`, xác định rõ:
1. **Lộ trình Dự án (Track):** `Track A (Xây mới sản phẩm/tính năng)`, `Track B (Chuyển đổi hệ thống lõi & Cutover)`, hay `Track C (Yêu cầu thay đổi CR sau chốt baseline)`.
2. **Miền Nghiệp vụ & Ràng buộc** (Ngân hàng/FinTech, SaaS, Y tế, E-Commerce, hạn chót pháp lý).
3. **Tài liệu Đã Có Sẵn** (để đánh dấu `DONE` các cổng đã xong và không làm lại thừa).

Nếu chưa rõ ngày Go-Live hoặc đầu mối ký duyệt, khởi tạo `ba-spec/MASTER.md` từ [templates/master-tracker-template.md](./templates/master-tracker-template.md) và đánh dấu `[CẦN XÁC NHẬN]`.

## Quy trình thực hiện

1. **Chọn Lộ trình & Khởi tạo `ba-spec/MASTER.md`:**
   - Tra cứu ma trận điều hướng 6 Cổng tại [assets/orchestration-gates-config.json](./assets/orchestration-gates-config.json) và [references/orchestration-6-gates.md](./references/orchestration-6-gates.md).
   - Sinh file `ba-spec/MASTER.md` từ [templates/master-tracker-template.md](./templates/master-tracker-template.md) liệt kê rõ tên file tài liệu, skill chuyên môn phụ trách và tiêu chí qua cổng.

2. **Điều phối Thực thi Tuần tự Qua 6 Cổng Chất lượng:**
   - **Cổng 1 — Khảo sát & Phạm vi:** `ba-stakeholder-scope` → `ba-elicitation-plan` → `ba-meeting-minutes`
   - **Cổng 2 — Phân tích Nghiệp vụ & Quy trình:** `ba-gap-ooa` → `ba-bpmn-architect` → `ba-brd-writer`
   - **Cổng 3 — Đặc tả Chức năng & Hành vi:** `ba-srs-writer` → `ba-usecase-spec` → `ba-uml-state-activity` → `ba-user-story`
   - **Cổng 4 — Thiết kế Kỹ thuật & Prototype:** `ba-screen-ui-spec` → `ba-wireframe-prototype` → `ba-rbac-audit-spec` → `ba-erd-data-model` → `ba-api-integration-spec`
   - **Cổng 5 — Dữ liệu SQL & Chuyển đổi Go-Live:** `ba-sql-analytics-report` → `ba-data-migration-cutover`
   - **Cổng 6 — Kiểm toán, UAT & Quản trị Thay đổi:** `ba-spec-reviewer` → `ba-uat-test-suite` → `ba-change-request-impact`
   - *Vì sao:* Truyền liên tục mã định danh (`OBJ -> BR -> FR -> SYS -> UC/US -> SCR/API -> TC`) qua từng cổng đảm bảo truy vết RTM `100%` không lọt yêu cầu mồ côi.
   - Xem ví dụ sổ theo dõi hoàn chỉnh tại [references/worked-example-master-tracker.md](./references/worked-example-master-tracker.md).

3. **Khóa Tiêu chí Qua Cổng & Xuất Gói Bàn giao Văn phòng:**
   - Không nhảy sang cổng sau khi tài liệu đầu vào đang `BLOCKED` hoặc chưa vượt qua validator nhúng.
   - Sau khi qua Cổng 6, có thể xuất trực tiếp gói `.docx` và `.xlsx` cho hội đồng ký duyệt bằng `scripts/export_office.py`.

4. **Tự kiểm định Sổ theo dõi:**
   - Chạy [scripts/validate_master_tracker.py](./scripts/validate_master_tracker.py):
     ```bash
     python3 scripts/validate_master_tracker.py <duong-dan-MASTER.md>
     ```

- **Cấu hình / Schema tĩnh (`assets/`):** [orchestration-gates-config.json](./assets/orchestration-gates-config.json) — Ma trận điều hướng 6 Cổng cho 3 lộ trình Greenfield, Migration & CR.

## Anti-Patterns & Rào chắn Nghiệp vụ
- **KHÔNG BAO GIỜ dồn cả 20 tài liệu vào một câu trả lời dài lê thê** — thực thi từng cổng, lưu từng file ra ổ cứng và cập nhật `MASTER.md`.
- **KHÔNG BAO GIỜ nhảy cóc từ 1 câu ý tưởng sang vẽ ERD/API** khi chưa chốt Phạm vi, `BR-xx` và `FR-xx` ở Cổng 1–2.
- **KHÔNG BAO GIỜ chuyển trạng thái tổng sang `READY_FOR_DEV` hoặc `SIGN_OFF`** khi Cổng 1–4 còn mục `PENDING`/`BLOCKED` hoặc còn nhãn `[CẦN XÁC NHẬN]`.

## Đầu ra chuẩn
1. **Sổ Theo dõi Tiến độ Dự án (`ba-spec/MASTER.md`)** theo mẫu [templates/master-tracker-template.md](./templates/master-tracker-template.md).
2. **Kết quả kiểm định `PASS` (`0` lỗi)** từ [scripts/validate_master_tracker.py](./scripts/validate_master_tracker.py).
3. **Chỉ dẫn Bước Kế tiếp** nêu đích danh skill chuyên môn cần chạy tiếp theo.
