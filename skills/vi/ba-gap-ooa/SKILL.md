---
name: ba-gap-ooa
description: >-
  Thực hiện GAP Analysis 5 khía cạnh (As-Is vs. To-Be theo Quy trình, Hệ thống, Dữ liệu, Tích hợp,
  Vận hành/Đào tạo) và Phân tích hướng đối tượng OOA 5 bước (Object, Attributes/Methods, Relationships,
  Actors, System Functions) kèm quy tắc phân biệt cứng Actor vs. Object.
  Dùng khi người dùng nói "GAP analysis", "phân tích khoảng cách", "As-Is To-Be", "OOA", "bảng đối tượng".
---

# BA GAP Analysis & Phân tích Hướng Đối Tượng (OOA)

## Mục tiêu & Ngữ cảnh
Chuyển hóa kết quả khảo sát (`Stakeholder Register`, `Biên bản họp`) thành phân tích hệ thống chặt chẽ thông qua **bảng GAP 5 khía cạnh (`GAP-xx`)** và **bảng đối tượng OOA** (làm tiền đề trực tiếp để vẽ ERD và Use Case).

Tham khảo checklist 5 khía cạnh, quy tắc lọc đối tượng và ví dụ mẫu eKYC tại [references/gap-5-dimensions-ooa.md](./references/gap-5-dimensions-ooa.md).

## Quy trình thực hiện

1. **Thực hiện GAP Analysis đủ 5 khía cạnh (`GAP-01..`):**
   - So sánh As-Is vs. To-Be trên đủ 5 trục: **Quy trình**, **Hệ thống / Chức năng**, **Dữ liệu**, **Tích hợp**, và **Con người / Vận hành / Đào tạo**.
   - Tách rạch ròi 6 cột: `Mã GAP | Khía cạnh | Hiện trạng (As-Is) | Mục tiêu (To-Be) | Khoảng cách (GAP) | Giải pháp đề xuất`.
   - Mọi thông tin hiện trạng chưa có → ghi `[CẦN XÁC NHẬN]`.

2. **Thực hiện OOA theo quy trình 5 bước:**
   - **Bước 1 — Danh sách Đối tượng (`Object List`):** Trích danh từ từ quy trình, gộp từ đồng nghĩa, suy ra **Object ngầm định** (VD: *"Khách hàng đặt món"* → suy ra `Đơn hàng`) và lọc theo phạm vi hệ thống (*System Scope*).
   - **Bước 2 — Thuộc tính & Hành vi:** Áp dụng công thức `Object = Attributes (dữ liệu lưu trữ) + Methods (hành động/đổi trạng thái)`.
   - **Bước 3 — Quan hệ giữa các Đối tượng:** Xác định quan hệ (`1-1`, `1-N`, `N-M`) làm tiền đề vẽ ERD.
   - **Bước 4 — Tác nhân (`Actors`):** Xác định người hoặc hệ thống bên ngoài tương tác/kích hoạt hệ thống.
   - **Bước 5 — Chức năng hệ thống:** Ánh xạ từ Methods + Actors sang danh sách `FR-xx` / `UC-xx`.

3. **Cổng kiểm soát `Actor` vs. `Object`:**
   - Rà soát từng dòng trong bảng OOA: chỉ giữ lại các đối tượng thực sự có **dữ liệu được lưu trữ bên trong hệ thống**.
   - Thực thể chỉ tương tác từ bên ngoài (không quản lý dữ liệu trong hệ thống này) chỉ được đặt ở cột **Actor**.

## Anti-Patterns & Guardrails (Bắt buộc tránh)
- **KHÔNG nhảy cóc viết Giải pháp (Solution) vào cột `GAP`:** Cột `GAP` phải nêu rõ *điểm thiếu/lệch* giữa As-Is và To-Be; giải pháp đặt riêng ở cột `Giải pháp đề xuất`.
- **KHÔNG bỏ quên Dữ liệu, Tích hợp và Đào tạo/Vận hành** trong bảng GAP (chỉ soi giao diện rất dễ vỡ khi Go-live).
- **KHÔNG biến Thuộc tính hoặc Tên App thành Object:** `Họ tên, SĐT, Địa chỉ` là thuộc tính của `Khách hàng`; tên ứng dụng (`ABC Mobile`) là ranh giới hệ thống, không phải Object.
- **KHÔNG nhầm `Actor` với `Object`:** Một thực thể có thể vừa là Actor vừa là Object (`Khách hàng`), hoặc chỉ là Actor nếu dữ liệu quản lý ở hệ thống khác (VD: *Giao dịch viên* quản lý bên HRM).

## Đầu ra chuẩn
1. **Bảng GAP Analysis 5 khía cạnh (`GAP-xx`)**.
2. **Bảng OOA chuẩn hóa** (`Object | Attributes | Methods | Relationships | Actors liên quan`).
3. **Danh sách `[CẦN XÁC NHẬN]`** sẵn sàng chuyển sang `ba-brd-writer` hoặc `ba-usecase-spec`.
