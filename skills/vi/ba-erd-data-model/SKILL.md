---
name: ba-erd-data-model
description: >-
  Thiết kế Sơ đồ Thực thể Kết hợp (PlantUML Crow's Foot ERD chuẩn 3NF) và Từ điển Dữ liệu doanh nghiệp
  (PK/FK/UK, tách bảng trung gian cho quan hệ N-N, kiểu DECIMAL(19,4) cho tiền tệ, phân loại mã hóa PII,
  Soft Delete vs. bảng sổ cái bất biến append-only) kèm kiểm định tự động bằng scripts/validate_erd_puml.py.
  Dùng khi cần "vẽ ERD", "thiết kế dữ liệu", "data dictionary", "từ điển dữ liệu", "thiết kế bảng CSDL".
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: \"1.1.0\"
  category: technical-design
  sdlc_phase: phase-4-technical-design
---

# BA Thiết kế Mô hình Dữ liệu ERD (Crow's Foot 3NF) & Từ điển Dữ liệu

## Mục tiêu & Ngữ cảnh
Chuyển hóa bảng đối tượng nghiệp vụ (`OOA`) và luật nghiệp vụ (`BR-xx`) thành **Sơ đồ Thực thể Kết hợp (PlantUML Crow's Foot ERD chuẩn 3NF)** đi kèm **Từ điển Dữ liệu (Data Dictionary)** chi tiết tới từng cột — được bảo vệ bởi trình kiểm định đồ thị & kiểu dữ liệu [scripts/validate_erd_puml.py](./scripts/validate_erd_puml.py) giúp bắt ngay lỗi thiếu Khóa chính, thực thể mồ côi, quan hệ Nhiều–Nhiều chưa phân rã, và lỗi dùng `FLOAT` cho tiền tệ trước khi chuyển sang DBA/Backend.

### Khi KHÔNG dùng (Negative Routing)
- **Mới ở bước bóc tách Tác nhân (`Actor`) vs. Đối tượng nghiệp vụ (`Object`) từ quy trình kinh doanh** → Dùng `ba-gap-ooa`.
- **Mô hình hóa vòng đời chuyển trạng thái (`Draft -> Approved -> Rejected`) của một thực thể** → Dùng `ba-uml-state-activity`.
- **Lập bảng ánh xạ chuyển đổi dữ liệu hệ thống cũ sang mới (`MAP-xx`) & Cutover** → Dùng `ba-data-migration-cutover`.
- **Viết câu lệnh SQL kiểm tra dữ liệu hoặc đặc tả báo cáo BI (`RPT-xx`)** → Dùng `ba-sql-analytics-report`.

## Cổng Kiểm tra Đầu vào
Trước khi thiết kế ERD và Từ điển dữ liệu, kiểm tra rõ 3 nhóm đầu vào:
1. **Danh sách Thực thể & Luật Bội số Quan hệ (Cardinality)** (ví dụ: 1 khách hàng mở được tối đa bao nhiêu ví/tài khoản? 1 đơn hàng áp dụng được nhiều mã giảm giá không?).
2. **Ràng buộc Tiền tệ, Pháp lý & Dữ liệu cá nhân (PII)** (loại tiền, số chữ số thập phân, trường PII cần mã hóa AES-256, thời hạn lưu trữ).
3. **Chính sách Xóa & Bất biến Dữ liệu** (bảng danh mục cho phép xóa mềm `deleted_at` vs. bảng bút toán sổ cái/audit bất biến `append-only`).

Nếu chưa rõ bội số tối đa, thời hạn lưu trữ hoặc chính sách mã hóa, vẫn khởi tạo mô hình từ [templates/erd-template.puml](./templates/erd-template.puml) và [templates/data-dictionary-template.md](./templates/data-dictionary-template.md), gắn nhãn `[CẦN XÁC NHẬN]` cho điểm chờ chốt — **tuyệt đối không tự đoán quan hệ 1-1 hay dùng `FLOAT` cho số tiền**.

## Quy trình thực hiện

1. **Chuẩn hóa Thực thể lên 3NF & Phân rã Quan hệ `N-N`:**
   - Đặt tên bảng `snake_case` theo quy chuẩn tại [references/erd-data-dictionary-rules.md](./references/erd-data-dictionary-rules.md).
   - Khai báo Khóa chính (`* <ten>_id : UUID <<PK>>` hoặc `BIGINT <<PK>>`) phía trên vạch ngăn `--` trong mọi khối `entity`.
   - Bắt buộc tách mọi quan hệ Nhiều–Nhiều (`N-N`) thành **bảng trung gian (Associative Junction Entity)** (`||--o{ bang_trung_gian }o--||`) có khóa chính/ràng buộc duy nhất và dấu thời gian hiệu lực.

2. **Áp dụng Chuẩn Kiểu Tiền tệ, Bảo mật PII & Cột Audit:**
   - **Độ chính xác tiền tệ:** Mọi cột số tiền, số dư, phí, hạn mức bắt buộc dùng `DECIMAL(19,4)` (kèm cột `currency_code : CHAR(3)`) — *vì sao:* kiểu `FLOAT`/`DOUBLE` biểu diễn nhị phân gây sai số làm tròn tích lũy trên sổ cái.
   - **Phân loại & Tìm kiếm trên trường PII mã hóa:** Với CCCD, SĐT, Email cần mã hóa `AES-256-GCM`, bổ sung cột băm một chiều `HMAC-SHA256` (`phone_hash <<UK>>`) nếu nghiệp vụ cần kiểm tra trùng hoặc tìm kiếm chính xác.
   - **Xóa mềm vs. Bất biến (`Append-Only`):** Dùng `deleted_at : TIMESTAMPTZ` cho bảng danh mục/hồ sơ; nghiêm cấm `UPDATE`/`DELETE` trên bảng bút toán tài chính và `audit_log` (điều chỉnh sai sót bằng bút toán đảo).
   - Tham khảo mô hình ví điện tử thực chiến tại [references/worked-example-ekyc-erd.md](./references/worked-example-ekyc-erd.md).

3. **Soạn Từ điển Dữ liệu (Data Dictionary):**
   - Điền đầy đủ [templates/data-dictionary-template.md](./templates/data-dictionary-template.md) gồm `Tên bảng`, `Tên cột`, `Kiểu SQL`, `PK/FK/UK/Index`, `Nullable`, `Mặc định`, `Phân loại PII`, và `Luật nghiệp vụ liên kết`.

4. **Vòng lặp Tự kiểm định Đồ thị ERD:**
   - Lưu mã PlantUML ra file `.puml` và chạy [scripts/validate_erd_puml.py](./scripts/validate_erd_puml.py):
     ```bash
     python3 scripts/validate_erd_puml.py <duong-dan-erd.puml>
     ```
   - Sửa ngay mọi lỗi thiếu khóa chính, sai tên thực thể ở đường nối, thực thể mồ côi, quan hệ `N-N` trực tiếp, hoặc dùng `FLOAT`/`DOUBLE` trên cột tiền tệ cho đến khi mã thoát = `0`.

- **Cấu hình / Schema tĩnh (`assets/`):** [sql-type-mapping.json](./assets/sql-type-mapping.json) — Cấu hình ánh xạ kiểu dữ liệu đa hệ quản trị CSDL & phân lớp mã hóa PII.

## Anti-Patterns & Rào chắn Nghiệp vụ
- **KHÔNG BAO GIỜ dùng `FLOAT`, `REAL` hoặc `DOUBLE` cho cột tiền tệ** (`amount`, `balance`, `so_du`, `so_tien`, `phi`, `han_muc`) — bắt buộc dùng `DECIMAL(19,4)`.
- **KHÔNG BAO GIỜ để nguyên đường nối Nhiều–Nhiều (`}o--o{`, `}|--|{`)** trên ERD mà chưa tách bảng trung gian.
- **KHÔNG BAO GIỜ biến tên màn hình UI, tác nhân bên ngoài hoặc gói tin JSON tạm thời thành bảng CSDL.**
- **KHÔNG BAO GIỜ xóa cứng (`Hard Delete`) giao dịch tài chính, hồ sơ định danh hoặc nhật ký audit.**
- **KHÔNG BAO GIỜ bỏ quên đánh chỉ mục (`Index`) trên các cột Khóa ngoại (`FK`)** của bảng giao dịch sản lượng lớn.

## Đầu ra chuẩn
1. **File PlantUML Crow's Foot ERD (`.puml`)** theo mẫu [templates/erd-template.puml](./templates/erd-template.puml) vượt qua [scripts/validate_erd_puml.py](./scripts/validate_erd_puml.py).
2. **Tài liệu Từ điển Dữ liệu (`.md`)** theo mẫu [templates/data-dictionary-template.md](./templates/data-dictionary-template.md) kèm danh sách `[CẦN XÁC NHẬN]` (nếu có).
3. **Bàn giao bước tiếp theo:** Chuyển cấu trúc bảng sang `ba-api-integration-spec`, `ba-sql-analytics-report` hoặc `ba-data-migration-cutover`.
