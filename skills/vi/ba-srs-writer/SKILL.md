---
name: ba-srs-writer
description: >-
  Biên soạn tài liệu Đặc tả Yêu cầu Phần mềm (SRS theo chuẩn ISO/IEC/IEEE 29148) hoặc Đặc tả
  Chức năng Hệ thống Doanh nghiệp (Enterprise FSD) chuyển hóa yêu cầu nghiệp vụ (FR-xx, BR-xx)
  thành đặc tả hệ thống tất định (SYS-xx), bối cảnh và giao diện tích hợp ngoại vi, bảng quyết định,
  công thức tính phí/lãi/làm tròn, tiến trình chạy ngầm Batch/Cron Job (CRON-xx), kiểm soát đồng thời
  và chỉ tiêu RTO/RPO định lượng. Kích hoạt khi người dùng yêu cầu "viết SRS", "tạo FSD",
  "đặc tả yêu cầu phần mềm", "đặc tả hệ thống", "đặc tả batch job / cron job".
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: \"1.1.0\"
  category: technical-design
  sdlc_phase: phase-3-functional-spec
---

# Chuyên gia Đặc tả SRS / Enterprise FSD (Chuẩn ISO/IEC/IEEE 29148)

## Mục đích & Bối cảnh
Làm cầu nối trực tiếp giữa Tài liệu Yêu cầu Nghiệp vụ (`BRD`: `OBJ-xx`, `BR-xx`, `FR-xx`) và đội ngũ Kỹ sư Phát triển / QA bằng cách tạo ra **Tài liệu Đặc tả Yêu cầu Phần mềm (SRS / Enterprise FSD)** rõ ràng, tất định và kiểm chứng được. Mỗi năng lực nghiệp vụ được phân rã thành các hành vi hệ thống nguyên tử (`SYS-xx`) gồm hợp đồng Đầu vào – Xử lý – Đầu ra, công thức tài chính và quy tắc làm tròn, bảng quyết định (Decision Table), tiến trình định kỳ (`CRON-xx`), cơ chế khóa phiên/đồng thời và chỉ tiêu khôi phục thảm họa (`RTO`, `RPO`).

### Khi nào KHÔNG sử dụng (Điều hướng Phân tách Kỹ năng)
- **Xác lập phạm vi dự án, KPI kinh doanh hoặc danh sách chức năng MoSCoW cấp cao:** Chuyển sang `ba-brd-writer` hoặc `ba-stakeholder-scope`.
- **Đặc tả kịch bản tương tác từng bước giữa Tác nhân và Hệ thống (`Main / Alternative / Exception Flow`):** Chuyển sang `ba-usecase-spec`.
- **Thiết kế bố cục màn hình Wireframe, 5 trạng thái UI và ma trận kiểm tra trường nhập liệu:** Chuyển sang `ba-screen-ui-spec`.
- **Mô hình hóa cơ sở dữ liệu 3NF, sơ đồ thực thể Crow's Foot `.puml` và từ điển dữ liệu:** Chuyển sang `ba-erd-data-model`.
- **Đặc tả hợp đồng OpenAPI 3.1 YAML, ánh xạ trường JSON và sơ đồ tuần tự API:** Chuyển sang `ba-api-integration-spec`.
- **Ma trận phân quyền RBAC/ABAC, kiểm soát chéo Maker–Checker (SoD) và nhật ký Audit bất biến:** Chuyển sang `ba-rbac-audit-spec`.

## Cổng Kiểm tra Đầu vào (Input Discovery Gate)
Trước khi viết SRS, rà soát tài liệu BRD, biên bản họp hoặc quy định nghiệp vụ đầu vào theo 4 nhóm thông tin:
1. **Mã truy vết thượng nguồn:** Danh sách mã `FR-xx` và `BR-xx` để liên kết hai chiều cho từng yêu cầu hệ thống `SYS-xx`.
2. **Ranh giới hệ thống & đối tác ngoại vi:** Core Banking, Cổng thanh toán, hệ thống AI OCR/eKYC, ERP, cổng SMS/ZNS/Email.
3. **Quy tắc tính toán & giờ khóa sổ (Cut-off):** Công thức phí/lãi/thuế, quy tắc làm tròn (`ROUND_HALF_UP` / `ROUND_HALF_EVEN`), độ chính xác thập phân và thời điểm khóa sổ cuối ngày (`EOD Cut-off`).
4. **Chỉ tiêu vận hành & khôi phục:** Lưu lượng đỉnh (`TPS`/`CCU`), độ trễ phân vị (`p95`/`p99`), `RTO` và `RPO`.

**Nguyên tắc Không Bịa Đặt:** Tuyệt đối không tự suy diễn biểu phí, lãi suất, giờ khóa sổ đối soát hoặc cam kết SLA. Vẫn khởi tạo khung tài liệu hoàn chỉnh từ [templates/srs-template.md](./templates/srs-template.md) nhưng đánh dấu rõ `[CẦN XÁC NHẬN]` kèm câu hỏi cụ thể cho Product Owner, Tài chính Kế toán hoặc Kiến trúc sư Hệ thống.

## Quy trình Thực hiện (Workflow)

1. **Xác lập Bối cảnh Hệ thống & Giao diện Ngoại vi (`EXT-xx`):**
   - Khởi tạo tài liệu theo mẫu [templates/srs-template.md](./templates/srs-template.md) và áp dụng tiêu chuẩn chất lượng ISO/IEC/IEEE 29148 tại [references/ieee29148-srs-rules.md](./references/ieee29148-srs-rules.md).
   - Định nghĩa đầy đủ các kết nối ngoại vi (`EXT-xx`): giao thức (`HTTPS REST`, `gRPC`, `SFTP`, `Kafka`), chiều gọi (`Inbound`/`Outbound`), cơ chế xác thực (`mTLS 1.3`, `OAuth2`, `HMAC-SHA256`), ngưỡng timeout và cơ chế ngắt mạch (Circuit Breaker). Việc khóa chặt ranh giới tích hợp ngay từ đầu giúp ngăn chặn rủi ro phát sinh phạm vi ngầm trong Sprint.

2. **Phân rã `FR-xx` thành Đặc tả Hệ thống Nguyên tử (`SYS-xx`):**
   - Mỗi yêu cầu `SYS-xx` tuân thủ cấu trúc **Sự kiện kích hoạt (Trigger) → Tiền điều kiện → Xử lý hệ thống tất định → Hậu điều kiện / Mã lỗi** và bắt buộc tham chiếu tối thiểu một mã `FR-xx`.
   - Lý do kỹ thuật: Một `FR` cấp nghiệp vụ (ví dụ: *"Mở tài khoản eKYC trực tuyến"*) thường ẩn chứa 5–10 trách nhiệm hệ thống độc lập (kiểm tra ảnh giấy tờ giả mạo, chấm điểm Liveness, sàng lọc danh sách cấm vận AML, cấp mã CIF Core Banking, đẩy thông báo). Tách thành `SYS-xx` nguyên tử giúp Dev/QA viết kiểm thử tự động chính xác 1:1.

3. **Chuẩn hóa Bảng Quyết định & Công thức Tính toán Tài chính:**
   - Thay thế các đoạn văn mô tả rẽ nhánh phức tạp bằng **Bảng Quyết định (Decision Table)** vét cạn tổ hợp điều kiện, không chồng chéo và không bỏ sót trường hợp biên.
   - Với nghiệp vụ tiền tệ, phí, lãi suất hoặc điểm thưởng: quy định rõ công thức đại số, độ chính xác tính toán trung gian (`DECIMAL(19,6)`), độ chính xác lưu trữ (`DECIMAL(19,4)` hoặc số nguyên `DECIMAL(19,0)` cho VND) và chế độ làm tròn (`ROUND_HALF_UP` / `ROUND_HALF_EVEN`) để triệt tiêu sai lệch làm tròn khi đối soát cuối ngày.

4. **Đặc tả Tiến trình Định kỳ Batch & Cron Job (`CRON-xx`):**
   - Mọi tiến trình quét/đối soát chạy ngầm (`CRON-xx`) bắt buộc định nghĩa đủ:
     - **Biểu thức lịch chạy & Múi giờ:** Ví dụ `0 30 23 * * * Asia/Ho_Chi_Minh`.
     - **Cửa sổ khóa sổ (Cut-off Window):** Khoảng thời gian nửa mở `[T_dau, T_cuoi)` theo dấu thời gian bất biến của máy chủ.
     - **Khóa phân tán & Tính bất biến (Lock & Idempotency):** Khóa chống chạy chồng lấn giữa nhiều Pod (`pg_try_advisory_lock` / `Redis Lock` / `SKIP LOCKED`) và khóa duy nhất giúp chạy lại an toàn khi gặp sự cố giữa chừng.
     - **Cơ chế Thử lại (Retry), Hàng đợi lỗi (DLQ) & Cảnh báo:** Số lần retry, khoảng giãn cấp số nhân (exponential backoff) và ngưỡng bắn cảnh báo vận hành.

5. **Quy định Kiểm soát Phiên, Đồng thời & NFR Định lượng (`RTO` / `RPO`):**
   - Xác định vòng đời token/phiên, giới hạn đăng nhập đa thiết bị, khóa bi quan (`FOR UPDATE NOWAIT`) cho số dư/tồn kho và khóa lạc quan (`version`) cho cấu hình.
   - Định lượng đầy đủ `NFR-xx` gồm độ trễ (`p95`, `p99`), thông lượng (`TPS`), độ sẵn sàng (`99.95%`), **Thời gian khôi phục mục tiêu (`RTO`)** và **Điểm khôi phục dữ liệu mục tiêu (`RPO`)**. Tham khảo ví dụ mẫu ngân hàng số tại [references/worked-example-ekyc-srs.md](./references/worked-example-ekyc-srs.md).

6. **Kiểm tra Chất lượng Tự động bằng Script:**
   - Chạy công cụ kiểm định [scripts/validate_srs_doc.py](./scripts/validate_srs_doc.py) trên tệp SRS vừa biên soạn (dùng cờ `--allow-tbc` cho bản nháp đang khảo sát; chạy không cờ trước khi trình ký chính thức) và xử lý triệt để mọi lỗi truy vết hoặc thiếu thông số.

- **Cấu hình / Schema tĩnh (`assets/`):** [srs-cron-rto-config.json](./assets/srs-cron-rto-config.json) — Cấu hình chuẩn Cron job & ngưỡng khôi phục RTO/RPO theo IEEE 29148.

## Anti-Patterns & Rào chắn Nghiệp vụ
- **TUYỆT ĐỐI KHÔNG để tồn tại `SYS-xx` mồ côi không gắn mã `FR-xx`:** Mọi hành vi hệ thống không truy vết được về yêu cầu nghiệp vụ đều là rủi ro phình đại phạm vi (scope creep).
- **TUYỆT ĐỐI KHÔNG dùng kiểu `FLOAT`/`DOUBLE` hoặc bỏ trống quy tắc làm tròn tiền tệ:** Bắt buộc khai báo `DECIMAL` và quy tắc làm tròn cụ thể.
- **TUYỆT ĐỐI KHÔNG mô tả `CRON-xx` chung chung kiểu *"chạy vào ban đêm"*:** Phải chỉ rõ biểu thức cron, múi giờ, mốc cut-off, khóa chống chạy trùng, idempotency và kênh cảnh báo lỗi.
- **TUYỆT ĐỐI KHÔNG viết NFR cảm tính** (*"hệ thống chạy nhanh, ổn định, không mất dữ liệu"*): Bắt buộc lượng hóa bằng con số đo lường được kèm `RTO` và `RPO`.
- **TUYỆT ĐỐI KHÔNG nhồi nhét bố cục pixel UI hoặc câu lệnh DDL vật lý dài dòng vào SRS:** Giữ SRS tập trung vào hợp đồng hành vi hệ thống và chuyển giao chi tiết màn hình / CSDL sang các kỹ năng Pha 4.

## Sản phẩm Đầu ra Kỳ vọng (Expected Deliverables)
1. **Tài liệu SRS / Enterprise FSD chuẩn ISO/IEC/IEEE 29148** theo khung [templates/srs-template.md](./templates/srs-template.md) vượt qua kiểm định [scripts/validate_srs_doc.py](./scripts/validate_srs_doc.py).
2. **Ma trận Truy vết Yêu cầu (`FR-xx` ↔ `BR-xx` ↔ `SYS-xx` ↔ `CRON-xx`)** và danh mục điểm mở `[CẦN XÁC NHẬN]`.
3. **Bàn giao Hạ nguồn (Pha 4 Technical Design):**
   - Đặc tả màn hình, 5 trạng thái UI & kiểm tra trường dữ liệu → `ba-screen-ui-spec`
   - Phân quyền RBAC/ABAC, Maker–Checker SoD & Audit Log → `ba-rbac-audit-spec`
   - Sơ đồ thực thể ERD 3NF & Từ điển dữ liệu → `ba-erd-data-model`
   - Hợp đồng tích hợp OpenAPI 3.1, Mapping & Sequence Diagram → `ba-api-integration-spec`
