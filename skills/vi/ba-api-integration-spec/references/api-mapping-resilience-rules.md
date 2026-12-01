# Quy chuẩn Ánh xạ API, Phân loại Mã lỗi & Chịu lỗi Tích hợp (Resilience)

## 1. Ma trận Chống Trùng lặp, Timeout & Thử lại (Retry)

| Tình huống thực tế | Cơ chế kỹ thuật bắt buộc | Chuẩn đặc tả dành cho BA |
| :--- | :--- | :--- |
| **App gửi lại `POST` khi rớt mạng** | Header `Idempotency-Key` (`UUID`, TTL `24h`) | Cùng key + cùng payload hash → trả kết quả đã lưu; cùng key + khác payload → trả `409 ERR_IDEMPOTENCY_CONFLICT`. |
| **Đối tác ngoài phản hồi chậm / treo** | Hard Timeout + Circuit Breaker | Tách rõ connect timeout (`2s`) và read timeout (`5–10s`); ngắt mạch tạm thời (`30s`) nếu tỷ lệ lỗi `5xx`/timeout `> 50%`. |
| **Lỗi tạm thời `502 / 503 / 504 / 429`** | Exponential Backoff có giới hạn | Thử lại tối đa `3` lần (`1s`, `2s`, `4s` + jitter) **chỉ khi** có `Idempotency-Key` hoặc là lệnh `GET`. Cấm tự retry `400 / 401 / 403 / 422`. |
| **Nhận Webhook bất đồng bộ từ đối tác** | Chữ ký HMAC-SHA256 + Chống phát lại | Kiểm tra `X-Signature-256` + độ lệch `X-Timestamp <= 300s`; lưu `event_id UNIQUE` chống xử lý trùng, phản hồi `200/202` trong `< 2s`. |

---

## 2. Phân loại Chuẩn Mã lỗi HTTP & Mã lỗi Nghiệp vụ (`error_code`)

| HTTP Status | Ý nghĩa Chuẩn | Được Retry? | Ví dụ `error_code` |
| :---: | :--- | :---: | :--- |
| `400 Bad Request` | Sai cú pháp JSON, thiếu trường bắt buộc, sai định dạng Regex | Không | `ERR_VALIDATION_SCHEMA` |
| `401 Unauthorized` | Thiếu hoặc hết hạn JWT / Access Token | Sau khi refresh token | `ERR_AUTH_TOKEN_EXPIRED` |
| `403 Forbidden` | Đã đăng nhập nhưng thiếu quyền RBAC hoặc vi phạm nguyên tắc 4 mắt SoD | Không | `ERR_SOD_SELF_APPROVAL` |
| `404 Not Found` | Không tìm thấy bản ghi (hoặc khác phạm vi chi nhánh/tenant) | Không | `ERR_APPLICATION_NOT_FOUND` |
| `409 Conflict` | Trùng khóa duy nhất hoặc dùng lại `Idempotency-Key` với dữ liệu khác | Không | `ERR_IDEMPOTENCY_CONFLICT` |
| `422 Unprocessable Entity` | Đúng cú pháp nhưng vi phạm luật nghiệp vụ (`BR-xx`: chưa đủ 18 tuổi, không đủ số dư) | Không | `ERR_UNDERAGE_BR01` |
| `429 Too Many Requests` | Vượt ngưỡng gọi API hoặc bị khóa tạm do nhập sai OTP | Chờ `Retry-After` | `ERR_RATE_LIMIT_EXCEEDED` |
| `502 / 504 Gateway` | Hệ thống Core / Đối tác lỗi hoặc quá thời gian chờ (`fallback` sang hàng đợi nếu có) | Có (kèm Idempotency) | `ERR_UPSTREAM_TIMEOUT` |

---

## 3. Danh sách Kiểm tra Bảng Ánh xạ Trường (Field Mapping)

1. **Phân biệt `null`, không truyền trường, và chuỗi rỗng `""`:** Phải ghi rõ `""` được cắt về `null`, báo lỗi `400`, hay giữ nguyên.
2. **Chuẩn Ngày giờ & Múi giờ:** Ngày lịch (`dateOfBirth`) dùng `YYYY-MM-DD`; thời điểm giao dịch dùng `ISO-8601` có múi giờ (`2026-06-01T08:30:00Z`).
3. **Truyền Số tiền An toàn:** Dùng chuỗi thập phân `{ "amount": "250000.00", "currency": "VND" }` khớp biểu thức `^\d+(\.\d{1,4})?$`.
4. **Cột Quy định Che Log (`Log Masking`):** Đánh dấu rõ trường nào cần ẩn (`********1234` / `Redact`) ngay trong bảng đặc tả.
