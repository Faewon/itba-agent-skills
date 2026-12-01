---
name: ba-uml-state-activity
description: >-
  Sinh State Diagram và Activity Diagram bằng PlantUML (Swimlane, 10 ký hiệu chuẩn Activity,
  đầy đủ vòng đời trạng thái gồm hủy/hết hạn/từ chối) và tự động kiểm chứng đồ thị trạng thái
  bằng scripts/validate_state_puml.py để bắt lỗi trạng thái cụt (dead-end) và không tới được
  (unreachable). Dùng khi người dùng nói "state diagram", "biểu đồ trạng thái", "activity diagram",
  "biểu đồ hoạt động", "plantuml".
---

# BA UML State & Activity Diagrammer (PlantUML + Kiểm chứng Đồ thị)

## Mục tiêu & Ngữ cảnh
Mô hình hóa vòng đời đối tượng (**State Diagram**) và luồng xử lý chi tiết từ Use Case (**Activity Diagram**) dưới dạng mã **PlantUML** quản lý được bằng Git — đi kèm **script kiểm chứng đồ thị `scripts/validate_state_puml.py`** tự động phát hiện trạng thái cụt (*dead-end*) và trạng thái không thể tới (*unreachable*).

Tham khảo mẫu PlantUML chuẩn, 10 ký hiệu Activity và ví dụ vòng đời mở tài khoản tại [references/plantuml-state-activity.md](./references/plantuml-state-activity.md).

## Quy trình thực hiện

1. **Với State Diagram (Vòng đời 1 đối tượng):**
   - Chốt đúng **1 Object mục tiêu** (VD: `HoSoMoTaiKhoan`, `DonHang`, `TaiKhoanThanhToan`).
   - Liệt kê đầy đủ trạng thái, không bỏ sót nhóm trạng thái ngoại lệ: **Nháp / Chờ xử lý**, **Chờ hậu kiểm**, **Đã duyệt / Hoạt động**, **Từ chối**, **Hết hạn (Timeout)** và **Đã hủy / Đóng**.
   - Ghi rõ điều kiện chuyển trạng thái (`StateA --> StateB : trigger [điều kiện] / hành động`).
   - Bắt buộc có điểm bắt đầu `[*]` và ít nhất một điểm kết thúc `[*]`.

2. **Vòng lặp tự kiểm chứng đồ thị trạng thái (Self-Healing Loop):**
   - Lưu mã PlantUML ra file `.puml` và chạy:
     `python3 scripts/validate_state_puml.py <file.puml>`
   - Nếu script báo lỗi **unreachable state** (không đi tới được từ `[*]`), **dead-end state** (không có đường tới `[*]`), hoặc thiếu `@startuml`/`@enduml` → tự bổ sung nhánh chuyển trạng thái bị thiếu và chạy lại đến khi exit code `0`.

3. **Với Activity Diagram (Chuyển từ Đặc tả Use Case sang Luồng hoạt động):**
   - Ánh xạ từng bước của `UC-xx` vào đúng Swimlane (`|Khách hàng|`, `|Hệ thống|`, `|Ops Portal|`).
   - Dùng đầy đủ ký hiệu chuẩn: `start`, `stop`, `if (...) then (Có) ... else (Không) ... endif`, `fork / fork again / end fork`, và `repeat / repeat while`.
   - Mọi nhánh rẽ điều kiện phải gắn nhãn rõ ràng và kết thúc hợp lệ.

## Anti-Patterns & Guardrails (Bắt buộc tránh)
- **KHÔNG để trạng thái cụt (dead-end):** Mọi trạng thái không kết thúc phải có đường đi tiếp, retry, timeout hoặc kết thúc về `[*]`.
- **KHÔNG để trạng thái cô lập (unreachable):** Mọi trạng thái phải đi tới được bắt đầu từ `[*]`.
- **KHÔNG gộp vòng đời của 2 Object khác nhau vào chung 1 State Diagram.**
- **KHÔNG bỏ quên luồng hết hạn (timeout), hủy (cancel) và thử lại (retry)** ở các quy trình bất đồng bộ hoặc chờ phê duyệt.
- **KHÔNG thiếu cặp thẻ `@startuml` / `@enduml`.**

## Đầu ra chuẩn
1. **Bảng chuyển đổi trạng thái** (`Trạng thái nguồn | Sự kiện | Điều kiện | Trạng thái đích`).
2. **Mã PlantUML hoàn chỉnh** (`.puml`) đã pass `scripts/validate_state_puml.py`.
3. **Danh sách `[CẦN XÁC NHẬN]`** cho thời gian timeout hoặc giới hạn retry chưa chốt.
