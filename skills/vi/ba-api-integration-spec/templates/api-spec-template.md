# ĐẶC TẢ TÍCH HỢP API (`API-xx`)

- **Mã & Tên API:** `API-01 — <Tên Endpoint>`
- **Phương thức & Đường dẫn:** `POST /api/v1/<resource>`
- **Chiều tích hợp:** `<App -> Backend / Backend -> Đối tác ngoài / Nhận Webhook>`
- **Xác thực & Bảo mật:** `Bearer JWT (OAuth2)` · TLS 1.3 · Che PII trên Log
- **Chịu lỗi & SLA:** Timeout = `<5s / 10s>` · `Idempotency-Key` (`24h` TTL) · Rate Limit = `<60 req/phút>` (`[CẦN XÁC NHẬN]`)

---

## 1. Bảng Ánh xạ Trường Dữ liệu Request & Response (Source-to-Target)

| Chiều | JSON Path | Kiểu & Định dạng | Bắt buộc? | Xử lý Null / Mặc định | Quy tắc Kiểm tra & Biến đổi | Bảng.Cột Đích | Che Log |
| :---: | :--- | :--- | :-: | :--- | :--- | :--- | :---: |
| Req Header | `Idempotency-Key` | `UUIDv4` | Có | Trả `400` nếu thiếu | Khử trùng trong vòng `24h` (`NFR-04`). | `transactions.idempotency_key` | Không |
| Req Body | `$.amount` | `string` decimal | Có | Trả `400` nếu null | Ép kiểu `DECIMAL(19,4)`; kiểm tra `> 0.00` (`BR-01`). | `transactions.amount` | Không |
| Req Body | `$.currency` | `string (ISO-4217)` | Có | Mặc định `"VND"` | Khớp loại tiền tài khoản nguồn. | `transactions.currency_code` | Không |
| Req Body | `$.customerPhone` | `string (E.164)` | Có | Trả `400` nếu null | Mã hóa `AES-256-GCM` trước khi ghi CSDL. | `customers.phone_enc` | `******7890` |
| Resp Body | `$.data.transactionId` | `UUID` | Có | Không null khi `201` | Khóa chính giao dịch tự sinh. | `transactions.txn_id` | Không |
| Resp Body | `$.data.status` | `string (enum)` | Có | — | `'COMPLETED' \| 'PENDING_REVIEW' \| 'FAILED'` | `transactions.status` | Không |

---

## 2. Danh mục Mã lỗi HTTP & Nghiệp vụ

| HTTP Status | `error_code` | Điều kiện Xảy ra | Cho phép Retry? | Xử lý Phía Client / Đối tác |
| :-: | :--- | :--- | :-: | :--- |
| `400` | `ERR_SCHEMA_INVALID` | Thiếu trường bắt buộc hoặc sai định dạng | Không | Hiển thị lỗi inline tại trường nhập liệu. |
| `401` | `ERR_UNAUTHORIZED` | Token hết hạn hoặc không hợp lệ | Sau khi làm mới token | Gọi refresh token 1 lần, nếu lỗi yêu cầu đăng nhập lại. |
| `403` | `ERR_FORBIDDEN_RBAC` | Không đủ quyền RBAC hoặc vi phạm nguyên tắc 4 mắt SoD | Không | Hiển thị thông báo từ chối truy cập. |
| `409` | `ERR_IDEMPOTENCY_CONFLICT` | Gửi trùng `Idempotency-Key` nhưng khác dữ liệu đầu vào | Không | Sinh khóa mới cho thao tác chỉnh sửa mới. |
| `422` | `ERR_BUSINESS_RULE` | Vi phạm luật nghiệp vụ (`BR-xx`) | Không | Hiển thị thông báo nghiệp vụ tương ứng. |
| `429` | `ERR_RATE_LIMITED` | Vượt giới hạn tần suất gọi API | Có (`Retry-After`) | Tạm dừng theo số giây trong `Retry-After`. |
| `504` | `ERR_PARTNER_TIMEOUT` | Đối tác ngoài phản hồi quá ngưỡng timeout (`[CẦN XÁC NHẬN]`) | Có (giữ nguyên key) | Chuyển sang trạng thái `PENDING` chờ đối soát hoặc gọi lại an toàn. |

---

## 3. Tài liệu Kỹ thuật Đi kèm
- **Hợp đồng OpenAPI 3.1:** `openapi-template.yaml`
- **Sơ đồ Tuần tự:** `sequence-template.puml` (kiểm định qua `./scripts/validate_sequence_puml.py`)
