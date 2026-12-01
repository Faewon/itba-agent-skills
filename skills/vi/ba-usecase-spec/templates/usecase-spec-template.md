# Mẫu Đặc tả Use Case Chuẩn (13 Trường Bắt buộc)

## UC-01: Chuyển tiền Nhanh Liên ngân hàng 24/7

| STT | Trường Đặc tả | Nội dung Chi tiết |
| :-: | :--- | :--- |
| 1 | **Mã Use Case** | `UC-01` |
| 2 | **Tên Use Case** | Chuyển tiền Nhanh Liên ngân hàng 24/7 |
| 3 | **Độ ưu tiên & Tần suất** | Must Have · Tần suất cao (~50.000 giao dịch/ngày) |
| 4 | **Liên kết Yêu cầu** | `FR-01` (Chuyển tiền 24/7), `BR-01` (Hạn mức ngày), `BR-02` (Xác thực OTP), `NFR-04` (Idempotency Key) |
| 5 | **Mô tả Tóm tắt** | Cho phép khách hàng cá nhân đã đăng nhập chuyển tiền VND tức thời sang tài khoản ngân hàng khác qua số tài khoản hoặc mã VietQR kèm bước xác thực OTP. |
| 6 | **Tác nhân Chính (Primary Actor)** | Khách hàng Cá nhân (Ứng dụng Mobile Banking) |
| 7 | **Tác nhân Phụ (Secondary Actors)** | Cổng Chuyển mạch Liên ngân hàng (NAPAS), Dịch vụ SmartOTP / SMS OTP |
| 8 | **Sự kiện Kích hoạt (Trigger)** | Khách hàng chạm nút **"Chuyển tiền"** tại màn hình trang chủ Mobile Banking *(hành động khởi phát — tuyệt đối không ghi trạng thái sẵn có)*. |
| 9 | **Tiền điều kiện (Pre-Condition)** | 1. Khách hàng đã đăng nhập phiên hợp lệ *(tuyệt đối không vẽ `<<include>> Đăng nhập` trên sơ đồ)*.<br>2. Tài khoản thanh toán nguồn ở trạng thái `Active`, không bị phong tỏa.<br>3. Đã kích hoạt phương thức xác thực SmartOTP / SMS OTP. |
| 10 | **Hậu điều kiện (Post-Condition)** | **Cam kết thành công:** Trừ tiền tài khoản nguồn, lưu mã tham chiếu chuyển mạch, ghi sổ cái & Audit Log bất biến, gửi biên lai điện tử.<br>**Cam kết tối thiểu (Khi lỗi):** Không trừ tiền dở dang; `Idempotency-Key` chặn hạch toán trùng; ghi log lỗi kèm mã đối soát. |

### 11. Luồng chính (Main Flow — Happy Path)
1. **Tác nhân Chính** mở biểu mẫu chuyển tiền, chọn ngân hàng thụ hưởng và nhập số tài khoản nhận.
2. **Hệ thống** gọi Cổng Chuyển mạch (`Tác nhân Phụ`) truy vấn và hiển thị tên chủ tài khoản thụ hưởng.
3. **Tác nhân Chính** nhập số tiền chuyển (`10.000 VND <= số tiền <= 100.000.000 VND`) cùng nội dung chuyển khoản rồi bấm **"Tiếp tục"**.
4. **Hệ thống** kiểm tra số dư khả dụng, hạn mức giao dịch/ngày (`BR-01`) và hiển thị màn hình xác nhận giao dịch (số tiền, phí `0 VND`, tên người nhận).
5. **Tác nhân Chính** bấm **"Xác nhận"** và nhập mã SmartOTP 6 chữ số (`BR-02`).
6. **Hệ thống** xác thực OTP hợp lệ, gửi lệnh thanh toán kèm `Idempotency-Key` (`NFR-04`) sang Cổng Chuyển mạch, hạch toán trừ tiền, chuyển trạng thái lệnh sang `Completed` và hiển thị biên lai thành công.

### 12. Luồng thay thế (Alternative Flow — Nhánh khác nhưng VẪN thành công)
- **1a. Quét mã VietQR thay vì nhập tay số tài khoản:**
  1. Tại Bước 1, **Tác nhân Chính** chọn **"Quét mã VietQR"** và quét mã QR chuẩn EMVCo hợp lệ.
  2. **Hệ thống** tự động điền ngân hàng nhận, số tài khoản nhận và số tiền (nếu là QR động).
  3. Luồng quay lại **Luồng chính tại Bước 2** (với QR tĩnh) hoặc **Bước 4** (với QR động đã có số tiền).
- **4a. Lưu người nhận vào Danh bạ Thụ hưởng Tin cậy:**
  1. Tại Bước 4, **Tác nhân Chính** bật tùy chọn **"Lưu vào danh bạ thụ hưởng"** và nhập tên gợi nhớ.
  2. **Hệ thống** ghi nhận cờ lưu danh bạ sau khi giao dịch thành công ở Bước 6 và tiếp tục **Luồng chính tại Bước 5**.

### 13. Luồng ngoại lệ (Exception Flow — Lỗi / Thất bại, KHÔNG đạt Happy Path)
- **E1 (tại Bước 2) — Không tìm thấy tài khoản nhận hoặc Timeout cổng chuyển mạch:**
  1. Cổng Chuyển mạch trả mã `ACCOUNT_NOT_FOUND` hoặc quá thời gian chờ (`> 5 giây`).
  2. **Hệ thống** hiển thị lỗi tại chỗ `"Không thể kiểm tra tài khoản thụ hưởng. Vui lòng kiểm tra lại số tài khoản hoặc thử lại sau."` và khóa nút **"Tiếp tục"**; giữ người dùng ở Bước 1.
- **E2 (tại Bước 4) — Không đủ số dư hoặc vượt hạn mức ngày (`BR-01`):**
  1. Số tiền nhập vượt quá số dư khả dụng hoặc hạn mức còn lại trong ngày.
  2. **Hệ thống** báo lỗi đỏ dưới ô số tiền `"Số dư khả dụng không đủ"` hoặc `"Vượt hạn mức giao dịch trong ngày"` và chặn chuyển sang Bước 5.
- **E3 (tại Bước 6) — Nhập sai OTP quá số lần quy định (`BR-02`):**
  1. **Hệ thống** từ chối mã OTP sai; sau 3 lần sai liên tiếp, **Hệ thống** khóa chức năng xác thực chuyển tiền trong 15 phút, hủy lệnh nháp, ghi nhận cảnh báo bảo mật vào Audit Log và kết thúc Use Case.
