---
name: ba-api-integration-spec
description: >-
  Dùng khi cần "đặc tả API", "mapping API", "sequence diagram", "sơ đồ tuần tự", "tích hợp đối
  tác", "webhook". Soạn đặc tả tích hợp REST & Webhook API doanh nghiệp (API-xx), hợp đồng
  OpenAPI 3.1, Bảng ánh xạ Trường dữ liệu Nguồn–Đích (xử lý null/mặc định & quy tắc biến đổi),
  Bảng mã lỗi HTTP + Nghiệp vụ, cơ chế chịu lỗi (Idempotency-Key, timeout, exponential backoff,
  chữ ký HMAC webhook), và Sơ đồ Tuần tự PlantUML kiểm định bằng
  scripts/validate_sequence_puml.py.
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: "1.1.0"
  category: technical-design
  sdlc_phase: phase-4-technical-design
---

# BA Đặc tả Tích hợp API, Field Mapping & Sơ đồ Tuần tự (Sequence Diagram)

## Mục tiêu & Ngữ cảnh
Chuyển hóa đặc tả chức năng (`SRS` / `UC-xx`) và thiết kế bảng (`ERD`) thành **Hợp đồng Tích hợp REST / Webhook API (`API-xx`)**, **OpenAPI 3.1 YAML**, **Bảng Ánh xạ Trường dữ liệu Nguồn–Đích (Field Mapping)**, **Danh mục Mã lỗi HTTP & Nghiệp vụ**, cùng **Sơ đồ Tuần tự PlantUML (Sequence Diagram)** được kiểm định cú pháp tự động bởi [scripts/validate_sequence_puml.py](./scripts/validate_sequence_puml.py).

Phần lớn lỗi tích hợp nghiêm trọng trên Production không nằm ở luồng `200 OK`, mà nổ ra khi đối tác trả trường `null`, người dùng bấm đúp khi mạng chập chờn thiếu `Idempotency-Key`, hoặc gọi sang hệ thống ngoài bị timeout nhưng không có trạng thái xử lý dự phòng.

### Khi KHÔNG dùng (Negative Routing)
- **Thiết kế bảng CSDL chuẩn 3NF, khóa chính/khóa ngoại và Từ điển dữ liệu** → Dùng `ba-erd-data-model`.
- **Mô hình hóa vòng đời trạng thái (`Draft -> Approved`) của một đối tượng** → Dùng `ba-uml-state-activity`.
- **Vẽ quy trình nghiệp vụ liên phòng ban / đối tác theo chuẩn BPMN 2.0 (`.drawio`)** → Dùng `ba-bpmn-architect`.
- **Lập kế hoạch ETL chuyển đổi dữ liệu lịch sử hệ thống cũ sang mới & Cutover** → Dùng `ba-data-migration-cutover`.

## Cổng Kiểm tra Đầu vào
Trước khi viết đặc tả API tích hợp, kiểm tra rõ 3 nhóm thông tin:
1. **Chiều gọi & Giao thức Tích hợp** (Inbound hay Outbound, REST đồng bộ hay Webhook/Queue bất đồng bộ, chuẩn xác thực `OAuth2/mTLS/HMAC`).
2. **Tài liệu Payload Đối tác & Cam kết SLA** (ngưỡng timeout tối đa, giới hạn rate limit, chính sách gọi lại).
3. **Ràng buộc Thay đổi Trạng thái & Tài chính** (API có tạo đơn/trừ tiền/mở tài khoản bắt buộc gắn `Idempotency-Key` không?).

Nếu chưa có tài liệu kỹ thuật từ đối tác hoặc chưa chốt ngưỡng timeout, vẫn dựng đầy đủ khung hợp đồng từ [templates/api-spec-template.md](./templates/api-spec-template.md) và [templates/openapi-template.yaml](./templates/openapi-template.yaml), đánh dấu điểm chờ chốt là `[CẦN XÁC NHẬN]` — **tuyệt đối không tự bịa URL hay thuật toán ký số của bên thứ ba**.

## Quy trình thực hiện

1. **Xác lập Hợp đồng Endpoint, Xác thực & Khóa Chống Trùng (`API-xx`):**
   - Đặc tả rõ `Method`, `Path` (`/api/v1/...`), `Phân quyền Scope`, `Rate Limit`, và `SLA Timeout` theo mẫu [templates/api-spec-template.md](./templates/api-spec-template.md) và quy tắc tại [references/api-mapping-resilience-rules.md](./references/api-mapping-resilience-rules.md).
   - Bắt buộc gắn header `Idempotency-Key` (`UUIDv4`, hiệu lực `24h`) cho mọi API `POST` làm thay đổi dữ liệu/tài chính — *vì sao:* ngăn trừ tiền hai lần hoặc tạo trùng hồ sơ khi mạng di động/gateway tự động gửi lại gói tin.
   - Xuất kèm file hợp đồng chuẩn OpenAPI 3.1 từ [templates/openapi-template.yaml](./templates/openapi-template.yaml).

2. **Lập Bảng Ánh xạ Trường Dữ liệu Nguồn–Đích (Field Mapping Matrix):**
   - Ánh xạ tường minh từng trường Request & Response: `JSON Path | Kiểu & Định dạng | Bắt buộc? | Quy tắc xử lý Null/Mặc định | Logic Kiểm tra & Biến đổi | Cột Đích Table.Column | Che PII trên Log`.
   - Quy định rõ chuẩn thời gian `ISO-8601`, cách truyền số tiền dạng chuỗi thập phân cố định (`"250000.00"` kèm mã tiền `currency`, tránh sai số float của JSON), và quy tắc che PII trên log.

3. **Đặc tả Bảng Mã Lỗi HTTP + Nghiệp vụ & Cơ chế Chịu lỗi (Resilience):**
   - Tách rõ lỗi cú pháp (`400`), xác thực/phân quyền (`401`/`403`), xung đột khóa chống trùng (`409`), vi phạm luật nghiệp vụ `BR-xx` (`422`), quá tải (`429`), và lỗi/timeout đối tác (`502`/`504`) kèm cột `Cho phép Retry?`.
   - Với Webhook bất đồng bộ: bắt buộc kiểm tra chữ ký **HMAC-SHA256**, cửa sổ chống phát lại (`<= 300s`), và khử trùng theo `event_id`.
   - Xem ví dụ đầy đủ tích hợp eKYC OCR tại [references/worked-example-ekyc-ocr-api.md](./references/worked-example-ekyc-ocr-api.md).

4. **Vẽ & Kiểm định Tự động Sơ đồ Tuần tự PlantUML (Sequence Diagram):**
   - Dựng file `.puml` từ [templates/sequence-template.puml](./templates/sequence-template.puml) thể hiện đầy đủ nhánh `opt` (trúng cache `Idempotency-Key`) và `alt/else` (thành công, vi phạm `BR-xx`, đối tác timeout).
   - Chạy [scripts/validate_sequence_puml.py](./scripts/validate_sequence_puml.py) để đảm bảo cân bằng mọi khối `alt`/`opt`/`loop ... end` và `activate`/`deactivate` (mã thoát = `0`):
     ```bash
     python3 scripts/validate_sequence_puml.py <duong-dan-sequence.puml>
     ```

- **Cấu hình / Schema tĩnh (`assets/`):** [http-error-catalog.json](./assets/http-error-catalog.json) — Cấu hình danh mục mã lỗi HTTP/Nghiệp vụ & bảo mật Webhook chuẩn.

## Anti-Patterns & Rào chắn Nghiệp vụ
- **KHÔNG BAO GIỜ chỉ dán mỗi cục JSON mẫu `200 OK`** — bắt buộc phải có Bảng Field Mapping (xử lý `null`) và Bảng Mã lỗi `4xx`/`5xx`.
- **KHÔNG BAO GIỜ truyền số tiền qua JSON bằng kiểu số thực dấu phẩy động** dễ sai lệch làm tròn — hãy dùng chuỗi thập phân (`"1250000.00"`) kèm mã tiền `ISO-4217`.
- **KHÔNG BAO GIỜ cấu hình tự động retry lệnh `POST` tạo giao dịch** nếu chưa có `Idempotency-Key`.
- **KHÔNG BAO GIỜ ghi rõ (plaintext) CCCD, mã OTP, JWT token hay số thẻ** vào log tích hợp.
- **KHÔNG BAO GIỜ bàn giao sơ đồ Sequence `.puml` chưa qua kiểm định** bị thiếu từ khóa đóng khối `end`.

## Đầu ra chuẩn
1. **Tài liệu Đặc tả Tích hợp API (`API-xx`)** theo mẫu [templates/api-spec-template.md](./templates/api-spec-template.md).
2. **Hợp đồng OpenAPI 3.1 (`.yaml`)** theo mẫu [templates/openapi-template.yaml](./templates/openapi-template.yaml).
3. **Sơ đồ Tuần tự PlantUML (`.puml`)** vượt qua [scripts/validate_sequence_puml.py](./scripts/validate_sequence_puml.py).
4. **Bàn giao bước tiếp theo:** Chuyển danh sách mã lỗi & kịch bản gọi trùng sang `ba-uat-test-suite` (`TC-xx`) và kiểm toán tổng thể bằng `ba-spec-reviewer`.
