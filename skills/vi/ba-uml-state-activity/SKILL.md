---
name: ba-uml-state-activity
description: >-
  Sinh biểu đồ trạng thái (UML State Diagram) và biểu đồ hoạt động phân làn (Swimlane Activity
  Diagram) bằng PlantUML bao phủ trọn vẹn vòng đời một đối tượng (Pending, UnderReview, Approved,
  Rejected, Expired, Cancelled) cùng 10 ký hiệu Activity chuẩn, tích hợp script kiểm chứng đồ thị
  tự động bắt lỗi trạng thái cụt và cô lập. Kích hoạt khi người dùng yêu cầu "state diagram",
  "biểu đồ trạng thái", "vòng đời đối tượng", "activity diagram", "biểu đồ hoạt động", "state machine",
  hoặc "plantuml".
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: \"1.1.0\"
  category: behavioral-modeling
  sdlc_phase: phase-3-functional-spec
---

# BA UML State & Activity Diagrammer (PlantUML + Kiểm chứng Đồ thị)

## Mục tiêu & Ngữ cảnh
Mô hình hóa vòng đời của một đối tượng nghiệp vụ (**UML State Machine Diagram**) và luồng xử lý từng bước từ Use Case (**UML Swimlane Activity Diagram**) dưới dạng mã **PlantUML** quản lý được bằng Git — đi kèm bộ kiểm chứng đồ thị có hướng ([scripts/validate_state_puml.py](./scripts/validate_state_puml.py)) tự động bắt lỗi trạng thái cụt (*dead-end*), vòng lặp kẹt (*trapped cycle*) và trạng thái cô lập (*unreachable*) trước khi bàn giao cho đội phát triển.

## Tài nguyên Đi kèm (Chuẩn 5 Thành phần Độc lập)
- **Tài liệu tham chiếu:** [references/plantuml-state-activity.md](./references/plantuml-state-activity.md) — Chuẩn Bảng chuyển đổi trạng thái, mẫu vòng đời eKYC và 10 ký hiệu Activity cốt lõi.
- **Mẫu State Diagram:** [templates/state-template.puml](./templates/state-template.puml) — Khung PlantUML vòng đời chuẩn (`[*]`, `Pending`, `UnderReview`, `Approved`, `Rejected`, `Expired`, `Cancelled` → `[*]`) đã pass kiểm chứng.
- **Mẫu Activity Diagram:** [templates/activity-template.puml](./templates/activity-template.puml) — Khung Activity phân làn Swimlane tích hợp vòng lặp, rẽ nhánh và xử lý song song `fork` / `end fork`.
- **Script kiểm chứng đồ thị:** [scripts/validate_state_puml.py](./scripts/validate_state_puml.py) — Công cụ duyệt BFS hai chiều kiểm tra tính liên thông từ `[*]` đến `[*]`.

## Khi nào KHÔNG dùng (Negative Routing)
- **Đặc tả hợp đồng tích hợp API, mã lỗi HTTP hoặc vẽ Sequence Diagram giữa các microservice** → dùng `ba-api-integration-spec`.
- **Thiết kế mô hình thực thể liên kết (ERD), khóa chính/khóa ngoại và Từ điển dữ liệu** → dùng `ba-erd-data-model`.
- **Mô hình hóa quy trình nghiệp vụ tổng thể liên phòng ban / liên đối tác theo chuẩn BPMN 2.0 (Pool, Message Flow, Timer Boundary Event)** → dùng `ba-bpmn-architect`.
- **Viết bảng Đặc tả Use Case 13 trường (`UC-xx`: `Trigger`, `Pre-Condition`, `Main/Alternative/Exception Flow`)** → dùng `ba-usecase-spec`.
- **Viết User Story (`US-xx`) và tiêu chí chấp nhận `Giả sử/Khi/Thì` cho Sprint Backlog** → dùng `ba-user-story`.

## Quy trình thực hiện

1. **Với State Diagram (Mô hình hóa Vòng đời 1 Đối tượng):**
   - Chốt đúng **1 Object mục tiêu** (VD: `HoSoMoTaiKhoan`, `DonHang`, `TaiKhoanThanhToan`) gắn với mã `FR-xx` / `BR-xx`.
   - Khởi tạo từ mẫu [templates/state-template.puml](./templates/state-template.puml) và liệt kê đầy đủ trạng thái, bắt buộc bao phủ nhóm ngoại lệ: **Nháp / Chờ xử lý (`Pending`)**, **Đang thẩm định (`UnderReview`)**, **Đã duyệt (`Approved`)**, **Từ chối (`Rejected`)**, **Hết hạn (`Expired`)** và **Đã hủy (`Cancelled`)**.
   - Ghi rõ cú pháp chuyển tiếp: `StateA --> StateB : su_kien [dieu_kien_guard] / hanh_dong_he_thong`.
   - Bắt buộc có điểm khởi đầu `[*]`, ít nhất một điểm kết thúc `[*]`, và xuất kèm **Bảng Chuyển đổi Trạng thái**.

2. **Vòng lặp Tự Kiểm chứng Đồ thị Trạng thái (Self-Healing Loop):**
   - Lưu mã State Diagram ra file `.puml` và chạy script đi kèm:
     ```bash
     python3 ./scripts/validate_state_puml.py <duong_dan/state-diagram.puml>
     ```
   - Nếu phát hiện **unreachable state** (không đi tới được từ `[*]`), **dead-end / trapped state** (không có đường thoát về `[*]`), hoặc thiếu `@startuml` / `@enduml` → bổ sung cạnh chuyển trạng thái còn thiếu và chạy lại đến khi đạt exit code `0`.

3. **Với Activity Diagram (Ánh xạ Đặc tả Use Case sang Luồng Hoạt động):**
   - Ánh xạ từng bước của `UC-xx` vào đúng làn Swimlane (`|Khách hàng|`, `|Hệ thống|`, `|Chuyên viên Thẩm định|`) dựa trên [templates/activity-template.puml](./templates/activity-template.puml).
   - Áp dụng chuẩn 10 ký hiệu Activity trong [references/plantuml-state-activity.md](./references/plantuml-state-activity.md): `start`, `stop`, `:Hành động;`, mũi tên tuần tự, `if (...) then (Có) ... else (Không) ... endif`, điểm gộp luồng, `fork / fork again / end fork`, Swimlane và vòng lặp có giới hạn `repeat / repeat while`.
   - Mọi nhánh rẽ điều kiện phải loại trừ lẫn nhau, gắn nhãn rõ ràng và kết thúc hợp lệ.

- **Cấu hình / Schema tĩnh (`assets/`):** [plantuml-theme.cfg](./assets/plantuml-theme.cfg) — File cấu hình giao diện PlantUML skinparam chuẩn mực.

## Anti-Patterns & Rào chắn Nghiệp vụ
- **KHÔNG để trạng thái cụt (dead-end) hoặc vòng lặp kẹt:** Mọi trạng thái chưa kết thúc phải có đường đi tiếp, retry, timeout, hủy hoặc đóng về `[*]`.
- **KHÔNG để trạng thái cô lập (unreachable):** Mọi trạng thái khai báo phải đi tới được bắt đầu từ `[*]`.
- **KHÔNG gộp vòng đời của 2 Object khác nhau vào chung 1 State Diagram** (VD: `DonHang` và `VanDon` phải tách thành 2 sơ đồ riêng).
- **KHÔNG đặt tên trạng thái bằng động từ hành động tức thời** (VD: `Đang gửi Email`, `Đang kiểm tra form`); trạng thái phản ánh tình trạng lưu trữ bền vững, còn hành động đặt sau dấu `/` trên mũi tên.
- **KHÔNG bỏ quên luồng hết hạn (`timeout`), hủy (`cancel`) và giới hạn thử lại (`retry`)**; nếu nghiệp vụ chưa chốt con số thời gian SLA hoặc số lượt thử tối đa, bắt buộc gắn nhãn `[CẦN XÁC NHẬN]` thay vì tự suy diễn.
- **KHÔNG thiếu cặp thẻ `@startuml` / `@enduml`.**

## Đầu ra chuẩn
1. **Bảng Chuyển đổi Trạng thái** (`Trạng thái nguồn | Sự kiện | Điều kiện Guard | Hành động | Trạng thái đích`).
2. **Mã PlantUML hoàn chỉnh** (`.puml`) đã pass [scripts/validate_state_puml.py](./scripts/validate_state_puml.py) với exit code `0` (đối với State Diagram) và/hoặc mã Activity Diagram phân làn chuẩn.
3. **Danh sách câu hỏi mở (`[CẦN XÁC NHẬN]`)** cho các mốc SLA timeout hoặc giới hạn retry chưa chốt.
