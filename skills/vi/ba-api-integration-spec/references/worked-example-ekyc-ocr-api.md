# Ví dụ Thực tế: Đặc tả `API-02` Nộp Hồ sơ eKYC & Ánh xạ Tích hợp Đối tác OCR

- **Endpoint:** `POST /api/v1/ekyc/applications`
- **Xác thực & Header:** `Authorization: Bearer <JWT>`, `Idempotency-Key: <UUIDv4>` (Bắt buộc, TTL `24h`), `X-Correlation-ID: <UUIDv4>`
- **SLA & Chịu lỗi:** Thời gian phản hồi p95 `< 3.0s`; Read timeout gọi đối tác OCR = `10s` (nếu quá `10s` không tự retry mù mà chuyển trạng thái dự phòng `202 PendingOpsReview`).

---

## 1. Bảng Ánh xạ Trường Dữ liệu Nguồn–Đích (Field Mapping Matrix)

| JSON Path Nguồn | Kiểu & Định dạng | Bắt buộc? | Xử lý Null / Mặc định | Quy tắc Kiểm tra & Biến đổi Nghiệp vụ | Bảng.Cột Đích | Che Log |
| :--- | :--- | :-: | :--- | :--- | :--- | :---: |
| `header.Idempotency-Key` | `string (uuid)` | Có | Trả `400` nếu thiếu | Kiểm tra cache `24h` trước khi gọi sang đối tác OCR (`NFR-04`). | `onboarding_application.idempotency_key` | Không |
| `$.nationalId` | `string` `^\d{12}$` | Có | Trả `400` nếu null | Mã hóa `AES-256-GCM`; băm `HMAC-SHA256` kiểm tra trùng CCCD. | `identity_document.national_id_enc` | `********1234` |
| `$.fullName` | `string (2..150)` | Có | Trả `400` nếu null | `TRIM()`, chuẩn hóa `UTF-8 NFC`, gộp khoảng trắng thừa, in hoa. | `customer.full_name` | Một phần |
| `$.dateOfBirth` | `string (date)` | Có | Trả `400` nếu null | Đọc `YYYY-MM-DD`; kiểm tra đủ `>= 18` tuổi theo giờ server UTC+7 (`BR-01`). | `customer.date_of_birth` | `****-**-DD` |
| `$.initialDailyLimit.amount` | `string` decimal | Không | Mặc định `"50000000.00"` | Ép kiểu `DECIMAL(19,4)`; kiểm tra trần gói `<= 100.000.000 VND`. | `payment_account.daily_limit_amount` | Không |
| `vendor.ocrConfidence` | `number (0..1)` | — | `null` nếu timeout `504` | Nếu `>= 0.92` và `liveness >= 0.92` → duyệt thẳng STP `Active`; ngược lại vào `PendingOpsReview`. | `onboarding_application.ocr_confidence` | Không |

---

## 2. Danh mục Mã lỗi HTTP & Nghiệp vụ

| HTTP | `error_code` | Điều kiện Kích hoạt | Retry? | Hành vi Hiển thị trên App |
| :-: | :--- | :--- | :-: | :--- |
| `201` | — | Duyệt tự động STP (`ocr >= 0.92` & `liveness >= 0.92`), đã cấp tài khoản Core | — | Chuyển sang màn hình Mở tài khoản thành công. |
| `202` | — | Điểm khớp vùng xám (`0.75..0.91`) hoặc đối tác OCR timeout (`> 10s`), chuyển hậu kiểm 4 mắt | — | Hiển thị thông báo *"Đang thẩm định hồ sơ (< 15 phút)"*. |
| `400` | `ERR_INVALID_NATIONAL_ID` | Số CCCD không đúng 12 chữ số | Không | Báo lỗi trực tiếp dưới ô nhập số CCCD. |
| `409` | `ERR_IDEMPOTENCY_CONFLICT` | Gửi lại cùng `Idempotency-Key` nhưng nội dung gói tin đã thay đổi | Không | Sinh mã khóa mới khi người dùng chủ động sửa thông tin. |
| `422` | `ERR_UNDERAGE_BR01` | Khách hàng chưa đủ `18` tuổi (`BR-01`) | Không | Hiển thị hộp thoại thông báo điều kiện độ tuổi. |
| `422` | `ERR_DUPLICATE_NATIONAL_ID` | Số CCCD đã có hồ sơ khách hàng đang hoạt động | Không | Điều hướng sang màn hình Đăng nhập / Quên mật khẩu. |
