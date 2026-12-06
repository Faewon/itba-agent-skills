---
name: ba-gap-ooa
description: >-
  Kích hoạt khi cần "GAP analysis", "phân tích khoảng cách", "As-Is To-Be", "OOA", "bảng đối
  tượng". Thực hiện GAP Analysis 5 khía cạnh chuẩn ITBA (As-Is vs. To-Be trên Quy trình, Hệ
  thống, Dữ liệu, Tích hợp, Con người/Vận hành/Đào tạo) và Phân tích Hướng đối tượng OOA 5 bước
  (Domain Objects, Attributes, Methods, Relationships, Actors, System Functions) tách bạch Actor
  vs. Object.
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: "1.1.0"
  category: business-analysis
  sdlc_phase: phase-2-analysis
---

# BA GAP Analysis & Phân tích Hướng Đối Tượng (OOA)

## Mục tiêu & Ngữ cảnh
Chuyển hóa kết quả khảo sát (`Stakeholder Register`, `Biên bản họp`) thành phân tích hệ thống chặt chẽ thông qua **ma trận GAP 5 khía cạnh (`GAP-01..`)** và **bộ phân tích đối tượng OOA 5 bước** (`Object = Attributes + Methods`, tách biệt rõ với `Actors`)—tạo nền tảng trực tiếp để thiết kế ERD và đặc tả Use Case.

### Bộ tài nguyên đi kèm (4-Pillar Kit)
- **Biểu mẫu đầu ra chuẩn:** [templates/gap-ooa-template.md](./templates/gap-ooa-template.md)
- **Checklist 5 khía cạnh & Quy tắc lọc OOA:** [references/gap-5-dimensions-ooa.md](./references/gap-5-dimensions-ooa.md)
- **Script kiểm chứng tự động:** [scripts/validate_gap_ooa.py](./scripts/validate_gap_ooa.py)

## Khi nào KHÔNG sử dụng (Negative Routing)
- **KHÔNG dùng** để lập Ma trận Power–Interest hoặc bảng Stakeholder Register 10 cột → dùng `ba-stakeholder-scope`.
- **KHÔNG dùng** để tổng hợp ghi chú họp thô thành biên bản quyết định và email xác nhận → dùng `ba-meeting-minutes`.
- **KHÔNG dùng** để viết tài liệu đặc tả yêu cầu nghiệp vụ đầy đủ (`OBJ-xx`, `BR-xx`, `FR-xx` MoSCoW, `NFR-xx` lượng hóa) → dùng `ba-brd-writer`.
- **KHÔNG dùng** để viết kịch bản luồng Use Case chi tiết (Basic/Alternative/Exception flows) hoặc đặc tả màn hình → dùng `ba-usecase-spec` hoặc `ba-srs-writer`.
- **KHÔNG dùng** để vẽ sơ đồ quy trình BPMN 2.0 xuất file `.drawio` XML → dùng `ba-bpmn-architect`.

## Quy trình thực hiện

1. **Thực hiện GAP Analysis đủ 5 khía cạnh (`GAP-01..`):**
   - Dựa trên [templates/gap-ooa-template.md](./templates/gap-ooa-template.md) và [references/gap-5-dimensions-ooa.md](./references/gap-5-dimensions-ooa.md), đối chiếu As-Is vs. To-Be trên **đủ 5 khía cạnh bắt buộc**:
     1. **Quy trình (Process)**
     2. **Hệ thống / Chức năng (System / Features)**
     3. **Dữ liệu (Data)**
     4. **Tích hợp (Integration)**
     5. **Con người & Vận hành / Đào tạo (People & Operations)**
   - Giữ tách biệt 6 cột: `Mã GAP | Khía cạnh | Hiện trạng (As-Is) | Mục tiêu (To-Be) | Khoảng cách (GAP) | Giải pháp đề xuất`.
   - Mọi thông tin hiện trạng chưa được kiểm chứng → gắn `[CẦN XÁC NHẬN]`.

2. **Thực hiện OOA theo quy trình 5 bước:**
   - **Bước 1 — Danh sách Đối tượng (`Object List`):** Trích danh từ từ quy trình, gộp từ đồng nghĩa, suy ra **Object ngầm định** (VD: *"Khách hàng đặt món"* → suy ra `Đơn hàng`) và lọc theo ranh giới hệ thống (*System Scope*).
   - **Bước 2 — Thuộc tính & Hành vi:** Áp dụng công thức `Object = Attributes (dữ liệu lưu trữ) + Methods (hành vi / chuyển trạng thái)`.
   - **Bước 3 — Quan hệ giữa các Đối tượng:** Xác định bản số (`1–1`, `1–N`, `N–M`) làm tiền đề vẽ ERD.
   - **Bước 4 — Tác nhân bên ngoài (`Actors`):** Tách riêng người dùng hoặc hệ thống bên ngoài tương tác/kích hoạt hệ thống.
   - **Bước 5 — Chức năng hệ thống dự kiến:** Ánh xạ `Actors + Object Methods` sang danh sách `FR-xx` / `UC-xx`.

3. **Cổng kiểm soát `Actor` vs. `Object` & Kiểm chứng tự động:**
   - Rà soát từng dòng trong bảng **Domain Objects**: chỉ giữ thực thể có dữ liệu lưu trữ bền vững trong CSDL hệ thống này; thực thể quản lý ở hệ thống ngoài chỉ đặt ở bảng **Actors**.
   - Khi lưu kết quả ra file Markdown, chạy script kiểm chứng trước khi bàn giao:
     ```bash
     python3 ./scripts/validate_gap_ooa.py <duong-dan/gap-ooa.md>
     ```
   - Bổ sung ngay nếu thiếu bất kỳ khía cạnh GAP nào hoặc thiếu cột `Attributes` / `Methods` cho tới khi exit code bằng `0`.

- **Cấu hình / Schema tĩnh (`assets/`):** [gap-ooa-rules-config.json](./assets/gap-ooa-rules-config.json) — Cấu hình 5 khía cạnh GAP & quy tắc lọc đối tượng OOA 5 bước.

## Anti-Patterns & Rào chắn Nghiệp vụ
- **KHÔNG nhảy cóc viết Giải pháp vào cột `Khoảng cách (GAP)`:** Cột `GAP` chỉ nêu *điểm thiếu/lệch* giữa As-Is và To-Be; phương án xử lý đặt riêng ở cột `Giải pháp đề xuất`.
- **KHÔNG bỏ quên Dữ liệu, Tích hợp và Con người/Vận hành/Đào tạo** trong bảng GAP (chỉ soi tính năng màn hình rất dễ thất bại khi Migration và Go-live).
- **KHÔNG biến Thuộc tính đơn lẻ hoặc Tên App thành Object:** `Họ tên, SĐT, Địa chỉ` là thuộc tính của `KhachHang`; tên phần mềm (`ABC Mobile, Ops Portal`) là ranh giới hệ thống, không phải Object.
- **KHÔNG nhầm `Actor` với `Domain Object`:** Một thực thể có thể vừa là Actor vừa là Object (`KhachHang`), hoặc chỉ là Actor nếu vòng đời dữ liệu nằm ở hệ thống HRM/đối tác ngoài.
- **KHÔNG tự bịa số liệu hiện trạng As-Is:** Gắn `[CẦN XÁC NHẬN]` cho mọi giả định chưa được khách hàng xác nhận.

## Đầu ra chuẩn
1. **Bảng GAP Analysis 5 khía cạnh (`GAP-01..`)** phủ đủ Quy trình, Hệ thống, Dữ liệu, Tích hợp, Con người/Vận hành.
2. **Bộ OOA 5 bước chuẩn hóa** (`Bảng Actors` + `Bảng Domain Objects` đủ `Attributes` & `Methods` + `Bảng Chức năng dự kiến`), pass [scripts/validate_gap_ooa.py](./scripts/validate_gap_ooa.py).
3. **Danh sách `[CẦN XÁC NHẬN]`** sẵn sàng chuyển sang `ba-brd-writer`, `ba-bpmn-architect` hoặc `ba-usecase-spec`.
