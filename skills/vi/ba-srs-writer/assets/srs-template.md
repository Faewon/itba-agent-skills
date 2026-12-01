# ĐẶC TẢ YÊU CẦU PHẦN MỀM (SRS / ENTERPRISE FSD)

- **Tên Dự án / Hệ thống:** `<Tên Hệ thống>`
- **Mã Tài liệu & Phiên bản:** `SRS-<PHAN_HE>-v1.0`
- **Ngày lập:** `<YYYY-MM-DD>`
- **Người biên soạn (ITBA):** `<Họ tên ITBA>`
- **Tài liệu Cơ sở Thượng nguồn:** `<Mã và phiên bản tài liệu BRD>`

---

## 1. Mục đích, Phạm vi & Tổng quan Truy vết
- **Mục đích tài liệu:** Xác định tất định các hành vi chức năng cấp hệ thống (`SYS-xx`), ranh giới tích hợp ngoại vi (`EXT-xx`), quy tắc tính toán/làm tròn, tiến trình chạy ngầm (`CRON-xx`) và cam kết khôi phục hệ thống (`NFR-xx`).
- **Phạm vi trong hệ thống (In-Scope):** `<Dịch vụ API Khách hàng / Cổng Vận hành Nội bộ / Tiến trình Batch>`
- **Ngoài phạm vi (Out-of-Scope):** `<Bút toán sổ cái nội bộ Core Banking, thiết kế màu sắc giao diện chi tiết>`

---

## 2. Bối cảnh Hệ thống & Giao diện Ngoại vi (`EXT-xx`)

| Mã Giao diện | Hệ thống Ngoại vi | Chiều Kết nối | Giao thức & Xác thực | Timeout & Giới hạn Tải | Xử lý Lỗi / Dự phòng (Fallback) |
| :-: | :--- | :---: | :--- | :--- | :--- |
| `EXT-01` | `<Core Banking / Cổng Thanh toán>` | Outbound Sync | `HTTPS REST` + `mTLS 1.3` | Kết nối `1.000 ms`, Đọc `5.000 ms`, `200 RPS` | Mở Circuit Breaker khi lỗi `50%` (`30s`); giữ trạng thái `PENDING_SYNC` |
| `EXT-02` | `<Trung tâm Thông báo>` | Outbound Async | `Kafka / Webhook` + `HMAC-SHA256` | Timeout phát sự kiện `2.000 ms` | Cơ chế Transactional Outbox tự động thử lại theo cấp số nhân |

---

## 3. Đặc tả Yêu cầu Chức năng Hệ thống (`SYS-xx`)

| Mã SYS | Truy vết `FR-xx` / `BR-xx` | Sự kiện Kích hoạt & Tiền điều kiện | Xử lý Hệ thống Tất định | Hậu điều kiện & Mã Lỗi Ngoại lệ |
| :-: | :---: | :--- | :--- | :--- |
| `SYS-01` | `FR-01`, `BR-01` | Thiết bị đã xác thực gửi lệnh `POST /v1/orders` kèm `Idempotency-Key` hợp lệ. | Kiểm tra cấu trúc dữ liệu, xác minh tài khoản `ACTIVE`, khóa dòng kiểm tra số dư và ghi nhận giao dịch. | Trạng thái = `RESERVED` (`HTTP 201`); trả `HTTP 409` nếu trùng khóa không đồng nhất hoặc `HTTP 422` nếu không đủ số dư. |
| `SYS-02` | `FR-02`, `BR-02` | Hệ thống nhận phản hồi quyết toán đồng bộ hoặc Webhook từ `EXT-01`. | Xác thực chữ ký `HMAC-SHA256`, chuyển trạng thái bất biến `RESERVED -> SETTLED` và ghi sự kiện `EVT-01` vào Outbox. | Ghi sổ thành công nguyên tử; trả `HTTP 401` và ghi cảnh báo bảo mật nếu sai chữ ký số. |

---

## 4. Bảng Quyết định & Quy tắc Tính toán Tài chính

### 4.1. Bảng Quyết định Nghiệp vụ
| Mã Luật | Điều kiện A (`Giá trị <= Hạn mức`) | Điều kiện B (`Mức Rủi ro`) | Hành động Hệ thống | Trạng thái Đích | Mã Lý do / Lỗi |
| :-: | :-: | :-: | :--- | :--- | :--- |
| `R1` | Có | `LOW` | Xử lý tự động xuyên suốt (STP) | `APPROVED` | `NONE` |
| `R2` | Có | `MEDIUM` | Yêu cầu xác thực tăng cường OTP / Sinh trắc học | `STEP_UP_REQUIRED` | `AUTH_STEP_UP_01` |
| `R3` | Không | Bất kỳ | Từ chối giao dịch ngay lập tức | `REJECTED_LIMIT` | `LIMIT_EXCEEDED_02` |

### 4.2. Công thức Tính toán & Quy tắc Làm tròn
- **Công thức chuẩn:** `PhiGiaoDich = ROUND_HALF_UP(SoTienGiaoDich * TyLePhi, 0)` (đối với `VND`) hoặc lưu chuẩn `DECIMAL(19,4)`.
- **Bất biến kiểu dữ liệu:** Phép tính trung gian dùng `DECIMAL(19,6)`, cột tiền tệ lưu trữ dùng `DECIMAL(19,4)`. Nghiêm cấm dùng `FLOAT` hoặc `DOUBLE`.

---

## 5. Tiến trình Định kỳ Batch, Cron & Đối soát (`CRON-xx`)

| Mã Job | Truy vết `FR-xx` | Biểu thức Lịch & Múi giờ | Cửa sổ Khóa sổ (Cut-off) | Cơ chế Khóa & Idempotency | Chính sách Thử lại, DLQ & Cảnh báo |
| :-: | :---: | :--- | :--- | :--- | :--- |
| `CRON-01` | `FR-03` | `0 30 23 * * *` (`Asia/Ho_Chi_Minh`) | `[D-1 23:30:00+07, D 23:30:00+07)` trên cột `settled_at` | Khóa phân tán `pg_try_advisory_lock(700101)` + khóa duy nhất `(batch_date, tx_id)`, đọc từng lô `1.000` dòng | Thử lại tối đa `3` lần với backoff (`1p`, `5p`, `15p`); cô lập bản ghi lỗi sang bảng DLQ và bắn cảnh báo PagerDuty `P2` khi lệch đối soát hoặc chạy quá `30 phút`. |

---

## 6. Quản lý Phiên, Kiểm soát Đồng thời & Tính Bất biến
- **Chính sách phiên:** Access JWT `TTL = 15 phút`, Refresh Token `TTL = 7 ngày` xoay vòng một lần dùng.
- **Chống gửi trùng:** Bắt buộc truyền `Idempotency-Key` (`UUIDv4`, lưu vết `24 giờ`) cho mọi API `POST` làm thay đổi dữ liệu.
- **Kiểm soát đồng thời:** Khóa dòng bi quan (`SELECT ... FOR UPDATE NOWAIT`) khi biến động số dư; khóa lạc quan cột `version` cho dữ liệu cấu hình.

---

## 7. Yêu cầu Phi chức năng Định lượng (`NFR-xx`)

| Mã NFR | Nhóm Chỉ tiêu | Mục tiêu Định lượng Cụ thể | Phương pháp Kiểm chứng |
| :-: | :---: | :--- | :--- |
| `NFR-01` | Độ trễ & Thông lượng | API cốt lõi đạt `p95 <= 500 ms`, `p99 <= 1.000 ms` duy trì ở mức tải `300 TPS` (`3.000 CCU`). | Bộ kiểm thử tải k6 tự động |
| `NFR-02` | Độ sẵn sàng | Uptime hàng tháng `>= 99.95%` (không tính cửa sổ bảo trì định kỳ đã thông báo). | Giám sát Synthetic Probe mỗi `15s` |
| `NFR-03` | Khôi phục Thảm họa (`RTO` / `RPO`) | `RTO <= 15 phút` chuyển mạch dự phòng đa vùng tự động; `RPO = 0 giây` sao chép đồng bộ CSDL giao dịch (`RPO <= 5 phút` cho lưu trữ tệp). | Diễn tập DR định kỳ 6 tháng/lần |
| `NFR-04` | Bảo mật & Tuân thủ | Mã hóa đường truyền `TLS 1.3`, mã hóa dữ liệu tĩnh `AES-256-GCM` cho PII, lưu trữ nhật ký Audit WORM `10 năm`. | Kiểm tra kiến trúc bảo mật & quét DAST |

---

## 8. Điểm Mở & Danh mục Chờ Xác nhận Nghiệp vụ
- `< Liệt kê các câu hỏi nghiệp vụ đang chờ các bên liên quan phê duyệt trước khi chốt baseline >`
