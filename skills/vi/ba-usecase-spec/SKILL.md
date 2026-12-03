---
name: ba-usecase-spec
description: >-
  Vẽ biểu đồ Use Case bằng PlantUML (chuẩn ngữ nghĩa <<include>>, <<extend>>, Generalization) và
  viết bảng Đặc tả Use Case 13 trường (UC-xx) phân biệt rạch ròi Trigger vs. Pre-Condition và
  Alternative Flow (4a) vs. Exception Flow (E1), tích hợp script kiểm chứng tự động. Kích hoạt khi
  người dùng nói "use case", "vẽ use case", "đặc tả use case", "use case spec", "UC specification",
  "include extend", hoặc "luồng chính / luồng ngoại lệ".
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: \"1.1.0\"
  category: functional-spec
  sdlc_phase: phase-3-functional-spec
---

# BA Use Case Diagram & Đặc tả Use Case 13 Trường

## Mục tiêu & Ngữ cảnh
Xây dựng **Biểu đồ Use Case (PlantUML)** chuẩn UML và **Bảng Đặc tả Use Case 13 trường (`UC-xx`)** truy vết chặt chẽ về `FR-xx`, `BR-xx`, `NFR-xx` — đi kèm công cụ kiểm chứng tự động ([scripts/validate_usecase_spec.py](./scripts/validate_usecase_spec.py)) giúp đội Dev và QC nắm rõ từng bước tương tác Tác nhân ↔ Hệ thống mà không nhầm lẫn ngữ nghĩa.

## Tài nguyên Đi kèm (Chuẩn 5 Thành phần Độc lập)
- **Tài liệu quy tắc & ngữ nghĩa:** [references/usecase-rules-template.md](./references/usecase-rules-template.md) — Bảng phân biệt cốt lõi (`Trigger` vs `Pre-Condition`, `Alternative` vs `Exception`, `<<include>>` vs `<<extend>>` vs `Generalization`) và danh mục 13 trường.
- **Mẫu Đặc tả Use Case 13 trường:** [templates/usecase-spec-template.md](./templates/usecase-spec-template.md) — Khung Markdown `UC-xx` tách bạch `Trigger` vs `Pre-Condition`, `Luồng thay thế (4a)` vs `Luồng ngoại lệ (E1)`.
- **Mẫu PlantUML Use Case Diagram:** [templates/usecase-diagram-template.puml](./templates/usecase-diagram-template.puml) — Khung `rectangle` System Boundary, Primary/Secondary Actor, `<<include>>`, `<<extend>>` và Generalization (`--|>`).
- **Script kiểm chứng tự động:** [scripts/validate_usecase_spec.py](./scripts/validate_usecase_spec.py) — Kiểm tra mã `UC-\d+`, các trường bắt buộc và chặn lỗi vẽ `<<include>> Đăng nhập`.

## Khi nào KHÔNG dùng (Negative Routing)
- **Viết User Story (`US-xx`) chuẩn Agile (`Là / Tôi muốn / Để`), tách nhỏ theo INVEST và viết `Giả sử/Khi/Thì`** → dùng `ba-user-story`.
- **Mô hình hóa vòng đời 1 đối tượng (`Pending -> Approved -> Expired`) hoặc vẽ Activity Diagram phân làn Swimlane** → dùng `ba-uml-state-activity`.
- **Vẽ quy trình nghiệp vụ đầu-cuối liên phòng ban / đối tác theo chuẩn BPMN 2.0 (Pool, Message Flow)** → dùng `ba-bpmn-architect`.
- **Đặc tả API tích hợp (JSON payload, HTTP status code, Idempotency) và Sequence Diagram** → dùng `ba-api-integration-spec`.
- **Rà soát chất lượng tài liệu đặc tả (BRD/SRS/UC) và kiểm tra truy vết chéo trước khi bàn giao Dev** → dùng `ba-spec-reviewer`.

## Quy trình thực hiện

1. **Xác định System Boundary, Tác nhân Chính & Tác nhân Phụ:**
   - Đặt **Tác nhân Chính (Primary Actor)** bên trái và **Tác nhân Phụ (Secondary Actor)** (hệ thống ngoài như Cổng NAPAS, OCR/eKYC, SMS/SmartOTP gắn nhãn `<<Secondary>>`) bên phải khung `System Boundary`.
   - Cấp mã định danh duy nhất (`UC-01`, `UC-02`...) liên kết trực tiếp về `FR-xx` và `BR-xx`.

2. **Sinh mã PlantUML Use Case Diagram:**
   - Khởi tạo từ [templates/usecase-diagram-template.puml](./templates/usecase-diagram-template.puml): bọc trong `@startuml` / `@enduml`, khai báo `left to right direction` và khung `rectangle "<Tên hệ thống>" { ... }`.
   - Áp dụng nghiêm ngặt 3 quan hệ UML theo [references/usecase-rules-template.md](./references/usecase-rules-template.md):
     - `<<include>>`: Hành vi con bắt buộc luôn chạy kèm (`Base ..> Included : <<include>>`).
     - `<<extend>>`: Hành vi tùy chọn/có điều kiện (`Extension ..> Base : <<extend>>` — mũi tên hướng **từ Extension về Base**).
     - **Generalization (`--|>`)**: Chọn 1 trong N phương án chuyên biệt (`Con --|> Cha`, VD: *Chuyển tiền VietQR* `--|>` *Chuyển tiền*).

3. **Viết Bảng Đặc tả Use Case 13 trường (`UC-xx`):**
   - Điền trọn vẹn 13 trường chuẩn tại [templates/usecase-spec-template.md](./templates/usecase-spec-template.md): `Mã UC`, `Tên UC`, `Độ ưu tiên & Tần suất`, `Liên kết Yêu cầu`, `Mô tả Tóm tắt`, `Tác nhân Chính`, `Tác nhân Phụ`, `Sự kiện Kích hoạt (Trigger)`, `Tiền điều kiện (Pre-Condition)`, `Hậu điều kiện (Post-Condition: Thành công & Tối thiểu)`, `Luồng chính (Main Flow)`, `Luồng thay thế (1a, 4a...)` và `Luồng ngoại lệ (E1, E2...)`.
   - Gắn mã nhánh `Luồng thay thế` (`4a`) và `Luồng ngoại lệ` (`E1`) khớp chính xác với số thứ tự bước rẽ nhánh ở `Luồng chính`, nêu rõ bước quay lại hoặc kết thúc.

4. **Chạy Vòng lặp Kiểm chứng Tự động:**
   - Kiểm tra file `.md` và `.puml` bằng script đi kèm:
     ```bash
     python3 ./scripts/validate_usecase_spec.py <dac-ta-uc.md> [so-do-uc.puml]
     ```
   - Khắc phục triệt để các trường còn thiếu hoặc lỗi vẽ `<<include>> Đăng nhập` đến khi đạt exit code `0`.

- **Cấu hình / Schema tĩnh (`assets/`):** [usecase-13-fields-schema.json](./assets/usecase-13-fields-schema.json) — Cấu hình chuẩn 13 mục đặc tả Use Case & quy tắc mũi tên UML 2.5.

## Anti-Patterns & Rào chắn Nghiệp vụ
- **KHÔNG nhầm `Trigger` với `Pre-Condition`:** `Trigger` là **sự kiện/hành động** kích hoạt trực tiếp (gồm cả lịch *Cron/Batch Job*); `Pre-Condition` là **trạng thái tiên quyết** phải thỏa mãn trước khi bắt đầu (VD: *Đã đăng nhập, tài khoản `Active`*).
- **KHÔNG nhầm `Alternative Flow` với `Exception Flow`:** `Alternative Flow` (`4a`) đi nhánh khác nhưng **vẫn đạt kết quả thành công**; `Exception Flow` (`E1`) là **lỗi/ngoại lệ** không đạt hậu điều kiện thành công.
- **KHÔNG nối hàng loạt `<<include>>` tới `Đăng nhập` (`Login`) làm rối sơ đồ:** Bắt buộc đưa yêu cầu xác thực phiên đăng nhập vào mục `Pre-Condition`.
- **KHÔNG vẽ ngược chiều mũi tên `<<extend>>`:** Trong chuẩn UML, mũi tên `<<extend>>` luôn chỉ từ nhánh mở rộng về Use Case gốc.
- **KHÔNG dùng `<<include>>` để nối chuỗi bàn giao tuần tự theo thời gian** giữa nhiều Actor khác nhau (dùng Activity Diagram hoặc BPMN cho luồng tuần tự).
- **KHÔNG tự suy diễn hạn mức, thời gian timeout hoặc nội dung mã lỗi chưa được xác nhận:** Đánh dấu rõ `[CẦN XÁC NHẬN]` cho mọi quy tắc còn bỏ ngỏ.

## Đầu ra chuẩn
1. **Mã PlantUML Use Case Diagram** (`.puml` hoặc khối `plantuml`) đúng chuẩn System Boundary và quan hệ UML.
2. **Bảng Đặc tả Use Case 13 trường (`UC-xx`)** gắn mã truy vết `FR-xx` / `BR-xx` và pass [scripts/validate_usecase_spec.py](./scripts/validate_usecase_spec.py).
3. **Danh sách câu hỏi mở (`[CẦN XÁC NHẬN]`)** cho các quy tắc nghiệp vụ hoặc thông báo lỗi chưa chốt.
