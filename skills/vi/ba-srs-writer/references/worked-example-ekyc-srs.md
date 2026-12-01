# Ví dụ Thực tế: Đặc tả SRS Định danh Điện tử & Mở Tài khoản Ngân hàng Số (`eKYC-Core` v1.0)

Ví dụ hoàn chỉnh dưới đây minh họa cách kỹ năng `ba-srs-writer` chuyển hóa tài liệu `BRD` (`FR-01..FR-05`, `BR-01..BR-04`) thành tài liệu SRS chuẩn ISO/IEC/IEEE 29148 vượt qua bộ kiểm định tự động `validate_srs_doc.py`.

---

## 1. Thông tin Quản lý Tài liệu & Truy vết Thượng nguồn
- **Tên hệ thống:** Phân hệ Định danh Điện tử & Kích hoạt Tài khoản Thanh toán Hạng 2 (`eKYC-Core`)
- **Phiên bản:** `1.0.0`
- **Tài liệu cơ sở:** `BRD-EKYC-2026 v1.2` (`FR-01`..`FR-05`, `BR-01`..`BR-04`)

## 2. Bối cảnh Hệ thống & Giao diện Ngoại vi

### 2.1. Tóm tắt Ranh giới Hệ thống
`eKYC-Core` điều phối quy trình thu thập CCCD gắn chip, chấm điểm AI OCR/Liveness, sàng lọc danh sách cấm vận AML, khởi tạo hồ sơ khách hàng CIF trên Core Banking và đối soát cuối ngày. Giao diện Mobile App và sổ cái hạch toán nội bộ Core Banking nằm ngoài ranh giới lưu trữ trực tiếp của `eKYC-Core`.

### 2.2. Danh mục Giao diện Ngoại vi (`EXT-xx`)
| Mã Giao diện | Hệ thống Đối tác | Chiều Gọi | Giao thức & Xác thực | Timeout & Ngắt mạch | Xử lý Chịu lỗi (Fallback) |
| :-: | :--- | :---: | :--- | :--- | :--- |
| `EXT-01` | Nền tảng AI OCR & Liveness | Outbound Sync | `HTTPS REST` + `mTLS 1.3` | Kết nối `1s`, Đọc `4s`; ngắt mạch khi lỗi `50%` / `20` lệnh (`30s`) | Trả mã `503 EKYC_PROVIDER_BUSY`; cho phép khách thử lại sau `15s` |
| `EXT-02` | Hệ thống Sàng lọc AML / Cấm vận | Outbound Sync | `gRPC` + `OAuth2 Client Credentials` | Đọc `2s`; **Fail-Closed** | Giữ hồ sơ ở `COMPLIANCE_PENDING`; tuyệt đối không tự động duyệt |
| `EXT-03` | Dịch vụ Khởi tạo CIF Core Banking | Outbound Sync | `HTTPS REST` + `HMAC-SHA256` + `Idempotency-Key` | Kết nối `1s`, Đọc `5s` | Đẩy vào hàng đợi thử lại bất đồng bộ (`tối đa 5` lần); giữ trạng thái `PENDING_CORE` |
| `EXT-04` | Trung tâm Thông báo Đa kênh | Outbound Async | `Kafka` topic `ekyc.events.v1` | Producer ack `all`, retry `3` | Dùng bảng Transactional Outbox đảm bảo gửi tối thiểu một lần |

## 3. Đặc tả Yêu cầu Hệ thống Chi tiết (`SYS-xx`)

| Mã SYS | Truy vết Thượng nguồn | Sự kiện Kích hoạt & Tiền điều kiện | Hành vi Xử lý Tất định của Hệ thống | Hậu điều kiện & Xử lý Ngoại lệ |
| :-: | :-: | :--- | :--- | :--- |
| `SYS-01` | `FR-01`, `BR-01` | Khách hàng gửi số điện thoại qua `POST /v1/ekyc/sessions`; số điện thoại chưa gắn với mã CIF đang hoạt động. | Sinh phiên `UUIDv7` (`TTL = 30 phút`), phát mã OTP 6 chữ số ngẫu nhiên an toàn (`TTL = 120s`, tối đa `5` lần thử), băm OTP bằng `HMAC-SHA256` và phát sự kiện `EVT-01`. | Trạng thái phiên = `OTP_SENT`. Nếu SĐT đã có CIF, trả `HTTP 409 EKYC_PHONE_EXISTS`. Nhập sai quá 5 lần khóa SĐT `30 phút` (`HTTP 429`). |
| `SYS-02` | `FR-02`, `BR-02` | Phiên ở trạng thái `OTP_VERIFIED` tải lên ảnh mặt trước/sau CCCD gắn chip và video Liveness (`<= 8 MB`). | Kiểm tra mã băm SHA-256, xóa siêu dữ liệu tọa độ EXIF, mã hóa tệp `AES-256-GCM`, gọi `EXT-01` bóc tách OCR + Liveness và tính tuổi theo múi giờ `Asia/Ho_Chi_Minh`. | Nếu chưa đủ `18` tuổi (`BR-01`), chuyển sang `REJECTED_UNDERAGE` (`HTTP 422`). Ngược lại áp dụng Bảng Quyết định Mục 4. |
| `SYS-03` | `FR-03`, `BR-03` | Hồ sơ đạt điều kiện độ tuổi từ `SYS-02` và gọi `EXT-02` sàng lọc AML (`full_name`, `id_number`, `dob`). | Đánh giá đồng thời điểm OCR, điểm Liveness, mã băm chống trùng CCCD `id_number_hmac` và cờ cảnh báo AML trong cùng một giao dịch CSDL. | Lưu bản ghi `kyc_evaluations` và chuyển trạng thái sang `APPROVED_TIER_2`, `MANUAL_REVIEW`, `RESUBMIT_ID`, `REJECTED_SPOOF` hoặc `COMPLIANCE_HOLD`. |
| `SYS-04` | `FR-04`, `BR-04` | Hồ sơ chuyển sang `APPROVED_TIER_2` (duyệt tự động hoặc qua hậu kiểm Maker–Checker). | Gửi lệnh `POST /v1/cif` (`EXT-03`) kèm `Idempotency-Key = kyc_application_id` và hạn mức ghi nợ ngày mặc định `100.000.000 VND`. | Khi nhận `200 OK`, lưu `cif_number`, cập nhật `ACTIVE`, phát `EVT-02`. Nếu nhận `504`, giữ `PENDING_CORE` chờ tiến trình bù tự động. |
| `SYS-05` | `FR-05`, `BR-04` | Đồng hồ hệ thống kích hoạt job đối soát CIF cuối ngày (`CRON-01`). | Đối chiếu toàn bộ hồ sơ `APPROVED_TIER_2` và `PENDING_CORE` trong cửa sổ khóa sổ với tệp kết xuất CIF cuối ngày từ Core Banking. | Tự động đồng bộ các hồ sơ `PENDING_CORE` đã có CIF trên Core; phát cảnh báo P2 nếu phát hiện lệch trạng thái. |

## 4. Bảng Quyết định & Công thức Tính toán

### 4.1. Công thức Thưởng Kích hoạt Tài khoản Mới & Thuế TNCN (`BR-04`)
- **Tiền thưởng khuyến mại (`GrossBonus`):** `50.000 VND`.
- **Khấu trừ thuế TNCN tại nguồn (`PITWithholding`):** `0 VND` nếu tổng thưởng khuyến mại lũy kế trong tháng dương lịch `<= 10.000.000 VND`; ngược lại `PIT = ROUND_HALF_UP(GrossBonus * 0.10, 0)`.
- **Quy tắc kiểu dữ liệu:** Tính toán trung gian bằng `DECIMAL(19,4)`, hạch toán số nguyên VND `DECIMAL(19,0)` với `ROUND_HALF_UP`. Nghiêm cấm sử dụng `FLOAT` hoặc `DOUBLE`.

## 5. Đặc tả Tiến trình Batch & Cron Job (`CRON-xx`)

| Mã Job | Truy vết | Biểu thức Lịch & Múi giờ | Cửa sổ Khóa sổ (Cut-off) | Cơ chế Khóa & Idempotency | Chính sách Thử lại, DLQ & Cảnh báo |
| :-: | :-: | :--- | :--- | :--- | :--- |
| `CRON-01` | `FR-05`, `SYS-05` | `0 45 23 * * *` (`Asia/Ho_Chi_Minh`, chạy hàng ngày kể cả lễ Tết) | Khoảng nửa mở `[D 00:00:00+07, D 23:30:00+07)` theo `submitted_at` | Khóa phân tán PostgreSQL `pg_try_advisory_lock(910001)` + khóa duy nhất `(recon_date, kyc_application_id)`; đọc theo lô `500` bản ghi | Thử lại tối đa `3` lần với backoff (`2p`, `6p`, `18p`); ghi bản ghi lỗi vào `kyc_recon_dlq`; bắn cảnh báo PagerDuty `P2` nếu chạy quá `20 phút` hoặc có chênh lệch `>= 1`. |
| `CRON-02` | `FR-01`, `SYS-01` | `0 */15 * * * *` (`UTC`, mỗi 15 phút) | Các phiên quá hạn có `status IN ('OTP_SENT','ID_UPLOADED') AND expires_at < NOW() - INTERVAL '5 minutes'` | `SELECT id FROM kyc_sessions ... FOR UPDATE SKIP LOCKED LIMIT 1000`; chuyển trạng thái bất biến (idempotent) sang `EXPIRED` | Thử lại `2` lần (`30s` backoff) khi khóa dòng bận; bắn cảnh báo Slack `#ekyc-ops` nếu tồn đọng `> 10.000` phiên hết hạn. |

## 6. Kiểm soát Phiên, Đồng thời & Chống Gửi trùng
- **Giới hạn thiết bị đăng ký:** Đăng nhập tiếp tục hồ sơ trên thiết bị mới sẽ thu hồi hiệu lực JWT trên thiết bị cũ thông qua bộ đếm `session_epoch`.
- **Chống mở trùng tài khoản đồng thời:** Chỉ mục duy nhất có điều kiện trên `id_number_hmac` khi `status IN ('ACTIVE', 'PENDING_CORE', 'MANUAL_REVIEW', 'COMPLIANCE_HOLD')` chặn triệt để lỗi race condition khi hai yêu cầu gửi cùng mili-giây.

## 7. Yêu cầu Phi chức năng Định lượng (`NFR-xx`)

| Mã NFR | Nhóm Chỉ tiêu | Mục tiêu Định lượng Cụ thể | Phương pháp Kiểm chứng |
| :-: | :---: | :--- | :--- |
| `NFR-01` | Hiệu năng & Tải | API khởi tạo phiên OTP đạt `p95 <= 300 ms`, `p99 <= 600 ms`; luồng chấm điểm OCR+Liveness đạt `p95 <= 3.500 ms` ở tải `250 TPS` (`2.500 CCU`). | Kiểm thử tải tự động bằng k6 trên môi trường Staging |
| `NFR-02` | Độ sẵn sàng | Uptime cam kết hàng tháng `>= 99.95%` (hoạt động 24/7/365). | Probe giám sát mỗi `15s` và cảnh báo Prometheus |
| `NFR-03` | Khôi phục Thảm họa (`RTO` / `RPO`) | **`RTO <= 15 phút`** (chuyển đổi dự phòng tự động đa vùng AZ); **`RPO = 0 giây`** đối với CSDL PostgreSQL sao chép đồng bộ và **`RPO <= 5 phút`** đối với kho lưu trữ ảnh mã hóa liên vùng. | Diễn tập chuyển đổi dự phòng DR định kỳ hàng quý |
| `NFR-04` | Bảo mật & Dữ liệu Cá nhân | Truyền tải qua `TLS 1.3`; mã hóa `AES-256-GCM` cho ảnh CCCD và PII; che giấu 100% số CCCD/OTP trên nhật ký ứng dụng. | Quét SAST/DAST tự động và kiểm tra bộ lọc log |
