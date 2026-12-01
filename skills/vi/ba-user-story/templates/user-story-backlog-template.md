# Mẫu Product Backlog User Story Chuẩn Agile (INVEST + BDD Giả sử/Khi/Thì)

- **Epic:** Mở Tài khoản Trực tuyến Định danh Điện tử (eKYC)
- **Cổng kiểm soát chất lượng (DoR):** Đã kiểm chứng bằng `python3 ./scripts/validate_user_stories.py`

---

## US-01: Xác thực Số điện thoại Đăng ký bằng Mã OTP 6 Chữ số

- **Liên kết Yêu cầu:** `FR-01` (Đăng ký SĐT), `BR-01` (Giới hạn nhập sai & khóa OTP), `NFR-07` (Thời gian gửi OTP <= 5 giây)
- **Kênh / Vai trò:** Mobile App — Khách hàng Cá nhân mở tài khoản
- **Độ ưu tiên / Story Points:** Must Have · 3 SP
- **Câu User Story:**
  > **Là** Khách hàng Cá nhân mở tài khoản, **tôi muốn** xác thực số điện thoại di động bằng mã OTP 6 chữ số, **để** bắt đầu hồ sơ mở tài khoản trực tuyến an toàn và ngăn chặn giả mạo danh tính.

### Tiêu chí Chấp nhận (BDD `Giả sử / Khi / Thì`)
1. **AC-1 (Happy Path — Nhập đúng OTP trong thời hạn hiệu lực):**
   - **Giả sử** Khách hàng nhập số điện thoại 10 chữ số hợp lệ chưa có tài khoản và nhận được mã OTP 6 chữ số
   - **Khi** Khách hàng nhập chính xác mã OTP trong vòng 120 giây kể từ thời điểm phát hành
   - **Thì** hồ sơ chuyển trạng thái từ `Draft` sang `PendingEKYC`, hệ thống ghi nhận Audit Log `OTP_VERIFIED` và chuyển sang màn hình Chụp giấy tờ tùy thân.
2. **AC-2 (Điều kiện biên Business Rule — Nhập sai 3 lần liên tiếp `BR-01`):**
   - **Giả sử** phiên xác thực OTP đang hiệu lực và Khách hàng đã nhập sai 2 lần trước đó
   - **Khi** Khách hàng tiếp tục nhập sai mã OTP ở lần thứ 3
   - **Thì** hệ thống hủy hiệu lực mã OTP hiện tại, khóa chức năng yêu cầu/xác thực OTP của số điện thoại đó trong 15 phút và hiển thị thông báo `"Bạn đã nhập sai quá số lần quy định. Vui lòng thử lại sau 15 phút."`
3. **AC-3 (Ngoại lệ — Mã OTP hết hạn hiệu lực):**
   - **Giả sử** mã OTP đã phát hành quá 120 giây
   - **Khi** Khách hàng bấm "Xác nhận" với mã OTP đó
   - **Thì** hệ thống từ chối mã, hiển thị `"Mã OTP đã hết hạn. Vui lòng bấm Gửi lại mã mới."` và giữ nguyên trạng thái hồ sơ ở `Draft`.

### Kiểm tra INVEST (`US-01`)
| I | N | V | E | S | T | Ghi chú Tách nhỏ (Vertical Slice) |
| :-: | :-: | :-: | :-: | :-: | :-: | :--- |
| Đạt | Đạt | Đạt | Đạt | Đạt | Đạt | Giới hạn phạm vi trên Mobile App của Khách hàng; luồng hậu kiểm trên Ops Portal được tách sang `US-02`. |

---

## US-02: Thẩm định Hồ sơ eKYC Cần Hậu kiểm trên Cổng Vận hành (Ops Portal)

- **Liên kết Yêu cầu:** `FR-04` (Hậu kiểm hồ sơ eKYC), `BR-05` (Bắt buộc chọn lý do từ chối), `NFR-09` (Audit Log bất biến)
- **Kênh / Vai trò:** Cổng Vận hành Nội bộ (Ops Portal) — Chuyên viên Hậu kiểm
- **Độ ưu tiên / Story Points:** Must Have · 5 SP
- **Câu User Story:**
  > **Là** Chuyên viên Hậu kiểm, **tôi muốn** đối chiếu ảnh chụp giấy tờ, điểm tin cậy OCR/Liveness và phê duyệt hoặc từ chối hồ sơ kèm mã lý do chuẩn hóa, **để** xử lý chính xác các hồ sơ vùng xám mà vẫn tuân thủ quy định phòng chống gian lận KYC.

### Tiêu chí Chấp nhận (BDD `Giả sử / Khi / Thì`)
1. **AC-1 (Happy Path — Phê duyệt hồ sơ hậu kiểm hợp lệ):**
   - **Giả sử** Chuyên viên Hậu kiểm mở hồ sơ đang ở trạng thái `PendingOpsReview` (`0.70 <= diem_tin_cay < 0.90`)
   - **Khi** Chuyên viên xác nhận thông tin khớp giấy tờ gốc và bấm "Phê duyệt"
   - **Thì** hồ sơ chuyển sang trạng thái `Approved`, hệ thống lưu bản ghi Audit Log bất biến (`actor_id`, `timestamp`, `decision=APPROVED`) và kích hoạt luồng mở tài khoản.
2. **AC-2 (Ràng buộc Nghiệp vụ — Từ chối bắt buộc chọn lý do `BR-05`):**
   - **Giả sử** Chuyên viên Hậu kiểm đang mở màn hình chi tiết hồ sơ `PendingOpsReview`
   - **Khi** Chuyên viên bấm "Từ chối" nhưng chưa chọn mã lý do từ chối trong danh mục chuẩn
   - **Thì** hệ thống chặn thao tác gửi, tô đỏ trường Lý do từ chối và hiển thị `"Vui lòng chọn lý do từ chối trước khi xác nhận."`
3. **AC-3 (Ngoại lệ — Xung đột thao tác đồng thời giữa hai chuyên viên):**
   - **Giả sử** hồ sơ `#A-1042` đang được khóa xử lý bởi một Chuyên viên Hậu kiểm khác
   - **Khi** Chuyên viên thứ hai gửi lệnh Phê duyệt hoặc Từ chối lên hồ sơ `#A-1042`
   - **Thì** hệ thống trả mã lỗi `409 Conflict`, chặn ghi đè kết quả và làm mới trạng thái hàng đợi.

### Kiểm tra INVEST (`US-02`)
| I | N | V | E | S | T | Ghi chú Tách nhỏ (Vertical Slice) |
| :-: | :-: | :-: | :-: | :-: | :-: | :--- |
| Đạt | Đạt | Đạt | Đạt | Đạt | Đạt | Đã tách độc lập khỏi luồng chụp giấy tờ trên Mobile App để hoàn thành gọn trong 1 Sprint. |
