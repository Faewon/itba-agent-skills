# Quy tắc Kỹ thuật & Danh mục Kiểm tra Chất lượng SRS (ISO/IEC/IEEE 29148)

Tài liệu tham chiếu này quy định bộ tiêu chuẩn kỹ thuật giúp ITBA chuyển hóa Tài liệu Yêu cầu Nghiệp vụ (`BRD`) thành **Đặc tả Yêu cầu Phần mềm (SRS / Enterprise FSD)** tất định, không nhập nhằng và sẵn sàng cho lập trình / kiểm thử tự động.

---

## 1. Sáu Thuộc tính Chất lượng ISO/IEC/IEEE 29148 cho `SYS-xx`

| Thuộc tính | Quy tắc Kỹ thuật Bắt buộc | Ví dụ Sai (Loại bỏ) | Ví dụ Chuẩn (Chấp nhận) |
| :--- | :--- | :--- | :--- |
| **Nguyên tử (Atomic)** | Mỗi mã `SYS-xx` chỉ đặc tả một sự kiện kích hoạt và một trách nhiệm hệ thống gắn kết. Không gộp chung API đồng bộ với tiến trình đối soát ban đêm. | *"Hệ thống xác thực OTP, mở tài khoản, gửi email và chạy đối soát cuối ngày."* | `SYS-04`: *"Khi khách hàng nhập đúng mã OTP còn hạn trong 120 giây (`FR-02`), dịch vụ Onboarding chuyển trạng thái hồ sơ từ `OTP_PENDING` sang `CIF_PROVISIONING`."* |
| **Không nhập nhằng** | Loại bỏ hoàn toàn tính từ định tính (*nhanh, hợp lệ, phù hợp, thân thiện*). Mọi ngưỡng so sánh phải trích dẫn hằng số hoặc `BR-xx`. | *"Từ chối ảnh CCCD mờ hoặc độ tin cậy thấp."* | *"Khi điểm tin cậy OCR của bất kỳ trường bắt buộc nào (`id_number`, `full_name`, `dob`) `< 0.90` (`BR-03`), chuyển trạng thái hồ sơ sang `MANUAL_REVIEW_REQUIRED`."* |
| **Đầy đủ các nhánh** | Chỉ rõ kết quả luồng chính, lỗi dữ liệu đầu vào, lỗi quá thời gian chờ đối tác (Timeout) và hành vi khi nhận yêu cầu trùng lặp. | *"Gọi Core Banking tạo mã CIF."* | *"Gọi đồng bộ Core Banking `POST /cif` (`EXT-01`, timeout `5.000 ms`); nếu nhận `HTTP 504`, đẩy bản ghi vào hàng đợi `cif-retry-queue` và giữ trạng thái `PENDING_CORE`."* |
| **Kiểm chứng được** | QA có thể viết kịch bản kiểm thử tự động kiểm tra chính xác mã HTTP, trạng thái bản ghi hoặc sự kiện phát sinh. | *"Đảm bảo số dư ví luôn nhất quán khi giao dịch."* | *"Các yêu cầu trừ tiền đồng thời trên cùng `wallet_id` phải khóa dòng bi quan (`FOR UPDATE NOWAIT`) hoặc tuần tự hóa qua sổ cái sao cho bất biến `available_balance >= 0` luôn đúng."* |
| **Truy vết hai chiều** | Liên kết xuyên suốt `OBJ-xx` → `FR-xx` / `BR-xx` → `SYS-xx` → `TC-xx`. | `SYS-19` không ghi nguồn `FR-xx`. | `SYS-19` (`Truy vết: FR-06, BR-08`). |
| **Độc lập cài đặt nội bộ** | Đặc tả *hợp đồng hành vi quan sát được và bất biến dữ liệu*, không trói buộc tên biến nội bộ hay màu sắc CSS. | *"Sử dụng biến state `isKycPassed` trong Redux."* | *"Lưu trạng thái từng bước eKYC phía máy chủ để khách hàng khôi phục tiến trình đăng ký trong vòng 24 giờ (`FR-04`)."* |

---

## 2. Đặc tả Bối cảnh Hệ thống & Giao diện Ngoại vi (`EXT-xx`)

Mục 2 của mọi tài liệu SRS phải phân định rạch ròi **Ranh giới Hệ thống (System Boundary)**:
1. **Hệ thống Đang Đặc tả (In-Scope System):** Các dịch vụ microservice, worker, cơ sở dữ liệu do đội dự án trực tiếp xây dựng và vận hành.
2. **Hệ thống Đối tác / Ngoại vi (`EXT-xx`):** Core Banking, cổng thanh toán NAPAS/VietQR, nhà cung cấp AI OCR/Liveness, hệ thống sàng lọc AML, cổng thông báo ZNS/SMS/SMTP.
3. **Thông số bắt buộc trên từng `EXT-xx`:**
   - **Chiều kết nối & Giao thức:** `Outbound Sync HTTPS REST`, `Inbound Webhook`, `Kafka Event`, `SFTP Batch`.
   - **Bảo mật liên hệ thống:** `mTLS 1.3`, `OAuth 2.0 Client Credentials`, chữ ký số `HMAC-SHA256`, giới hạn dải IP.
   - **Ngưỡng chịu lỗi:** Connection timeout, Read timeout, ngưỡng mở Circuit Breaker (ví dụ: lỗi `>= 50%` trong 20 lệnh liên tiếp thì ngắt mạch `30s`) và chiến lược dự phòng (Fail-Closed với AML/Xác thực; Fail-Queued với thông báo).

---

## 3. Bảng Quyết định & Quy tắc Tính toán Tài chính

### 3.1. Nguyên tắc Đầy đủ của Bảng Quyết định
Khi nghiệp vụ phụ thuộc từ `N >= 2` điều kiện logic trở lên, bắt buộc lập bảng quyết định bao phủ toàn bộ `2^N` nhánh (hoặc rút gọn minh bạch bằng ký hiệu không phụ thuộc `-`), đảm bảo không mâu thuẫn và không bỏ trống tổ hợp biên.

Ví dụ — **Bảng Quyết định Phân luồng Phê duyệt Hồ sơ eKYC**:

| Mã Luật | Điểm OCR `>= 0.90` | Điểm Liveness `>= 0.85` | Trùng Danh sách AML | Trạng thái `kyc_status` | Hạn mức Giao dịch Ngày | Hành động Hệ thống / SLA |
| :-: | :-: | :-: | :-: | :--- | :--- | :--- |
| `R1` | Có | Có | Không | `APPROVED_TIER_2` | `100.000.000 VND` | Tự động gọi Core tạo CIF ngay lập tức |
| `R2` | Có | `0.70 .. 0.84` | Không | `MANUAL_REVIEW` | `0 VND` (Tạm khóa) | Đẩy hàng đợi Hậu kiểm Ops (`SLA <= 4 giờ`) |
| `R3` | `< 0.90` | `>= 0.70` | Không | `RESUBMIT_ID` | `0 VND` (Tạm khóa) | Yêu cầu chụp lại giấy tờ (tối đa 3 lần) |
| `R4` | Bất kỳ (`-`) | `< 0.70` | Không | `REJECTED_SPOOF` | `0 VND` (Tạm khóa) | Khóa đăng ký lại trong 24 giờ + Ghi log bảo mật |
| `R5` | Bất kỳ (`-`) | Bất kỳ (`-`) | **Có** | `COMPLIANCE_HOLD` | `0 VND` (Tạm khóa) | Giữ im lặng, bắn cảnh báo AML (`EVT-09`), không tiết lộ lý do AML cho khách |

### 3.2. Đặc tả Công thức Tiền tệ, Lãi suất & Làm tròn
Mọi phép tính phí, thuế GTGT, lãi ngày, tỷ giá hoặc hoàn tiền phải ghi rõ 5 yếu tố:
1. **Công thức toán học tường minh:** Ví dụ `LãiNgày = (SốDưCuốiNgày * LãiSuấtNăm) / 365`.
2. **Quy ước đếm ngày:** `Actual/365 Fixed`, `Actual/360` hoặc `30/360`.
3. **Độ chính xác trung gian vs. Lưu trữ:** Trung gian dùng `DECIMAL(19,6)`; hạch toán VND làm tròn về `DECIMAL(19,0)` (lưu cột `DECIMAL(19,4)`), ngoại tệ USD/EUR làm tròn `2` chữ số thập phân.
4. **Chế độ làm tròn:** `ROUND_HALF_UP` (chuẩn bán lẻ/thuế tại Việt Nam) hoặc `ROUND_HALF_EVEN` (làm tròn ngân hàng).
5. **Thứ tự áp trần/sàn:** Chỉ rõ mức phí tối thiểu/tối đa (`min_fee` / `max_fee`) áp dụng *trước* hay *sau* thuế GTGT.

---

## 4. Đặc tả Tiến trình Batch, Cron & Đối soát (`CRON-xx`)

Mọi tiến trình chạy ngầm (`CRON-xx`) trong SRS bắt buộc khai báo đủ 7 thuộc tính kỹ thuật:
1. **Mã Job & Truy vết `FR-xx`:** Ví dụ `CRON-01` → `FR-08`.
2. **Lịch chạy & Múi giờ:** Biểu thức Cron (`0 15 23 * * *`) kèm múi giờ IANA (`Asia/Ho_Chi_Minh`), nêu rõ quy tắc chạy ngày nghỉ/lễ Tết.
3. **Cửa sổ dữ liệu khóa sổ (Cut-off Window):** Khoảng nửa mở `[T_cutoff_truoc, T_cutoff_hien_tai)` dựa trên cột thời gian hạch toán bất biến (`settled_at`).
4. **Cơ chế khóa chống chạy chồng (Distributed Lock):** Dùng `pg_try_advisory_lock` hoặc Redis lease lock để ngăn 2 instance Kubernetes quét trùng cùng một lô.
5. **Phân trang theo khóa (Keyset Chunking):** Đọc theo lô `500–1.000` bản ghi bằng `WHERE id > :last_id ORDER BY id ASC LIMIT 1000` (cấm dùng `OFFSET` trên bảng lớn).
6. **Tính bất biến khi chạy lại (Idempotency):** Ràng buộc duy nhất `(recon_date, tx_id)` để khi tiến trình khởi động lại ở lô thứ 42 sẽ tự động bỏ qua 41 lô đã hoàn tất, tuyệt đối không hạch toán kép.
7. **Thử lại (Retry), Hàng đợi lỗi (DLQ) & Cảnh báo:** Số lần thử lại (`3 lần`, giãn cách `1p / 5p / 15p`), bảng cách ly bản ghi lỗi và cảnh báo PagerDuty/Slack khi chạy quá thời gian trần hoặc lệch đối soát.

---

## 5. Kiểm soát Đồng thời, Phiên & Chỉ tiêu `RTO` / `RPO`
- **Quản lý phiên:** Access Token `TTL = 15 phút`, Refresh Token xoay vòng `TTL = 7 ngày`, thu hồi tức thì toàn bộ phiên khi đổi mật khẩu/PIN hoặc phát hiện gian lận.
- **Chống gửi trùng & Xung đột ghi:** Bắt buộc `Idempotency-Key` (`UUIDv4`, lưu `24 giờ`) cho các lệnh `POST` thay đổi trạng thái; khóa lạc quan `version` cho cấu hình (`HTTP 409 Conflict`).
- **Khôi phục thảm họa (`NFR-xx`):**
  - **`RTO` (Recovery Time Objective):** Thời gian tối đa để khôi phục dịch vụ trở lại hoạt động sau sự cố hạ tầng (ví dụ `RTO <= 15 phút`).
  - **`RPO` (Recovery Point Objective):** Khoảng dữ liệu tối đa chấp nhận mất tính theo thời gian (ví dụ `RPO = 0 giây` với CSDL giao dịch đồng bộ; `RPO <= 5 phút` với kho lưu trữ file bất đồng bộ).
