---
name: ba-usecase-spec
description: >-
  Vẽ Use Case Diagram bằng PlantUML (chuẩn quan hệ <<include>>, <<extend>>, Generalization)
  và viết bảng Đặc tả Use Case (Use Case Specification) đầy đủ, phân biệt rạch ròi Trigger vs.
  Pre-Condition và Alternative Flow vs. Exception Flow.
  Dùng khi người dùng nói "use case", "vẽ use case", "đặc tả use case", "UC spec", "include extend".
---

# BA Use Case Diagram & Đặc tả Use Case (Specification)

## Mục tiêu & Ngữ cảnh
Sinh **Use Case Diagram (PlantUML)** chuẩn UML và **bảng Đặc tả Use Case (`UC-xx`)** liên kết trực tiếp với mã `FR-xx`, `BR-xx`, giúp Dev và QC hiểu chính xác từng bước tương tác, luồng thay thế và luồng ngoại lệ mà không mơ hồ.

Tham khảo bảng phân biệt các cặp khái niệm cốt lõi, mẫu bảng đặc tả và khung PlantUML tại [references/usecase-rules-template.md](./references/usecase-rules-template.md).

## Quy trình thực hiện

1. **Xác định System Boundary, Primary Actor & Secondary Actor:**
   - Đặt **Primary Actor** (người khởi phát giá trị) bên trái và **Secondary Actor** (hệ thống ngoài như Cổng thanh toán, OCR, SMS/Firebase) bên phải khung `System Boundary`.
   - Gán mỗi Use Case một mã duy nhất toàn dự án (`UC-01`, `UC-02`...) liên kết ngược về `FR-xx`.

2. **Sinh mã PlantUML Use Case Diagram:**
   - Bọc trong `@startuml` / `@enduml`, dùng `left to right direction` và khung `rectangle "<Tên hệ thống>" { ... }`.
   - Áp dụng đúng 3 quan hệ UML:
     - `<<include>>`: Bắt buộc thực hiện (`Base ..> Included : <<include>>`).
     - `<<extend>>`: Tùy chọn/có điều kiện (`Extension ..> Base : <<extend>>` — mũi tên hướng **từ Extension về Base**).
     - **Generalization (`--|>`)**: Bắt buộc chọn 1 trong N phương án con (VD: *Thanh toán QR* `--|>` *Thanh toán*).

3. **Viết bảng Đặc tả Use Case (`UC-xx`) đầy đủ:**
   - Đủ các mục bắt buộc theo [references/usecase-rules-template.md](./references/usecase-rules-template.md): `UC ID`, `Tên UC`, `Liên kết FR/BR`, `Actors`, `Trigger`, `Pre-Condition`, `Post-Condition`, `Main Flow`, `Alternative Flow` và `Exception Flow`.
   - Đánh số nhánh `Alternative Flow` và `Exception Flow` bám sát số bước của `Main Flow` (VD: `4a`, `6a`).

## Anti-Patterns & Guardrails (Bắt buộc tránh)
- **KHÔNG nhầm `Trigger` với `Pre-Condition`:** `Trigger` là **hành động/sự kiện** kích hoạt trực tiếp (gồm cả lịch chạy *cron/batch job*); `Pre-Condition` là **trạng thái/điều kiện** phải thỏa trước đó (VD: *Đã đăng nhập, tài khoản Active*).
- **KHÔNG nhầm `Alternative Flow` với `Exception Flow`:** `Alternative Flow` đi nhánh khác nhưng **vẫn đạt kết quả thành công** (VD: *Quét QR thay vì nhập tay*); `Exception Flow` là **lỗi/ngoại lệ** không đạt Happy Case (VD: *Không đủ số dư, OTP hết hạn*).
- **KHÔNG nối hàng loạt `<<include>>` tới `Đăng nhập` làm rối sơ đồ:** Đưa yêu cầu đăng nhập vào mục `Pre-Condition`.
- **KHÔNG vẽ ngược chiều mũi tên `<<extend>>`:** Trong chuẩn UML, `<<extend>>` luôn hướng từ nhánh mở rộng về Use Case gốc.
- **KHÔNG dùng `<<include>>` để mô tả chuỗi bàn giao theo thời gian** giữa nhiều Actor khác nhau (chuỗi tuần tự phải vẽ bằng Activity Diagram hoặc BPMN).

## Đầu ra chuẩn
1. **Mã PlantUML Use Case Diagram** (`@startuml ... @enduml`).
2. **Bảng Đặc tả Use Case (`UC-xx`)** đầy đủ, gắn mã truy vết `FR-xx` / `BR-xx`.
3. **Danh sách `[CẦN XÁC NHẬN]`** cho các luật nghiệp vụ hoặc thông báo lỗi chưa rõ.
