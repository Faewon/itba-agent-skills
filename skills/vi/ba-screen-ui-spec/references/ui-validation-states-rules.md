# Quy chuẩn Kỹ thuật Đặc tả Màn hình: 5 Trạng thái UI, Kiểm tra Trường & Chống Bấm Đúp

Tài liệu tham chiếu này chuẩn hóa phương pháp đặc tả giao diện (`SCR-xx`) dành cho Mobile App, Web Khách hàng và Cổng Vận hành Nội bộ (`Ops Portal`).

---

## 1. Khung 5 Trạng thái Giao diện Bắt buộc (5 Mandatory UI States)

Mọi màn hình `SCR-xx` bắt buộc đặc tả hành vi tường minh cho đủ 5 trạng thái sau:

| Trạng thái UI | Điều kiện Kích hoạt | Yêu cầu Hiển thị & Hành vi Giao diện | Bảo toàn Dữ liệu & Khả năng Tiếp cận |
| :--- | :--- | :--- | :--- |
| **1. `Empty` (Trống)** | Mở màn hình lần đầu, chưa có bản ghi hoặc bộ lọc không khớp kết quả nào. | Phân biệt rõ **Trạng thái Khởi đầu Chưa có Dữ liệu** (hình minh họa + nút CTA chính) với **Không Tìm thấy Kết quả Lọc** (*"Không có giao dịch khớp bộ lọc"* + nút *"Xóa bộ lọc"*). | Tự động đặt con trỏ vào ô nhập đầu tiên trên hộp thoại Desktop; hỗ trợ `aria-live="polite"`. |
| **2. `Loading` (Đang tải)** | Đang gọi `GET` lấy dữ liệu ban đầu, chuyển trang hoặc đang gửi lệnh `POST/PUT`. | Dùng hiệu ứng khung xương (**Skeleton Shimmer**) giữ nguyên bố cục khi tải trang; hiển thị vòng xoay spinner trên nút bấm và khóa ô nhập khi đang gửi biểu mẫu. | Quy định ngưỡng timeout giao diện (ví dụ `10s`) để thoát khỏi vòng xoay vô tận sang trạng thái `Error`. |
| **3. `Populated / Success` (Có dữ liệu / Thành công)** | Nhận dữ liệu hợp lệ (`200 OK`) hoặc thực thi lệnh thành công (`201 Created`). | Quy định thứ tự sắp xếp mặc định (`created_at DESC`), số dòng mỗi trang (`20 dòng`), dấu phân cách hàng nghìn (`1.250.000 VND`), định dạng ngày giờ (`DD/MM/YYYY HH:mm GMT+7`). | Giữ vị trí cuộn danh sách hoặc hiển thị thông báo xác nhận rõ ràng trước khi chuyển trang. |
| **4. `Error` (Lỗi)** | Vi phạm kiểm tra trường tại Client, nhận mã `HTTP 4xx/5xx` hoặc đứt kết nối mạng. | **Tuyệt đối giữ nguyên dữ liệu người dùng đã nhập!** Lỗi `400/422` hiển thị chữ đỏ ngay dưới trường `[FLD-xx]` và tự động cuộn tới trường lỗi đầu tiên; lỗi `500/503/Mất mạng` hiện thanh cảnh báo kèm nút **Thử lại**. | Không bao giờ hiển thị mã lỗi SQL, stack trace hay tên máy chủ nội bộ ra màn hình người dùng. |
| **5. `Disabled / Read-Only` (Vô hiệu / Chỉ đọc)** | Vai trò người dùng không có quyền sửa/duyệt, bản ghi đã khóa sổ (`APPROVED`/`CLOSED`) hoặc vi phạm kiểm soát chéo. | Chuyển ô nhập sang chế độ chỉ đọc; làm mờ hoặc ẩn nút thao tác kèm chú giải Tooltip nêu rõ lý do (*"Bạn không thể phê duyệt yêu cầu do chính mình khởi tạo — Chính sách SoD"*). | Mọi ràng buộc khóa nút trên UI phải được kiểm tra đối xứng ở tầng Backend `API-xx`. |

---

## 2. Quy tắc Kỹ thuật cho Ma trận Kiểm tra Trường 10 Cột (`FLD-xx`)

1. **`Mã Trường` (`FLD-01..`):** Định danh cố định liên kết trực tiếp với sơ đồ Wireframe, danh mục lỗi API và kịch bản kiểm thử QA.
2. **`Nhãn Hiển thị`:** Chuỗi văn bản chính xác hiển thị trên giao diện (kèm đơn vị tiền tệ như `(VND)` nếu có).
3. **`Điều khiển (Control)`:** Thành phần UI cụ thể (`Text Input`, `Numeric Input`, `Select Dropdown`, `Async Combobox`, `Date Picker`, `OTP 6 ô`, `File Dropzone`, `Toggle`).
4. **`Kiểu (Type)`:** Kiểu dữ liệu logic (`String`, `Digits`, `Decimal`, `ISO Date`, `Boolean`, `Enum`, `File`).
5. **`Bắt buộc (Mandatory)`:** `Có`, `Không` hoặc `Có điều kiện (khi FLD-03 = 'DOANH_NGHIEP')`.
6. **`Độ dài Min/Max`:** Giới hạn số ký tự (`min..max`), miền giá trị số (`10.000 .. 100.000.000`) hoặc dung lượng tệp (`<= 5 MB`). Bắt buộc khớp với độ rộng cột trong `ba-erd-data-model`.
7. **`Regex / Định dạng`:**
   - Tự động cắt khoảng trắng thừa hai đầu (`trim()`) trước khi kiểm tra (trừ ô mật khẩu).
   - Chuẩn hóa bảng mã Unicode dựng sẵn **`NFC`** cho họ tên/địa chỉ tiếng Việt để tránh lỗi từ chối ký tự dấu tổ hợp (`NFD`) khi dán từ nguồn khác.
   - Loại bỏ dấu phẩy/chấm phân cách hàng nghìn trước khi đóng gói JSON gửi xuống API.
8. **`Mặc định / Che giấu`:** Giá trị khởi tạo ở trạng thái `Empty` và quy tắc che thông tin nhạy cảm (`********5678` cho CCCD, tự động điền mã OTP từ SMS).
9. **`Quy tắc Chỉnh sửa`:** Điều kiện trạng thái hồ sơ và vai trò được phép sửa (`Cho sửa khi DRAFT; Chỉ đọc khi status != DRAFT`).
10. **`Thông báo lỗi Inline`:** Câu thông báo tiếng Việt chuẩn mực, lịch sự và hướng dẫn cách nhập đúng cho từng tình huống (`Bắt buộc`, `Sai định dạng`, `Vi phạm quy tắc nghiệp vụ`).

### Chuẩn Thời điểm Kích hoạt Kiểm tra (Validation Timing)
- **`onChange`:** Lọc ký tự bàn phím số, cập nhật bộ đếm ký tự (`142/200`) và xóa thông báo lỗi ngay khi người dùng sửa đúng.
- **`onBlur`:** Kiểm tra định dạng/regex khi người dùng rời ô nhập (tránh báo đỏ gây khó chịu khi mới gõ ký tự đầu tiên).
- **`onSubmit`:** Quét toàn bộ trường bắt buộc và kiểm tra chéo liên trường (`Từ ngày <= Đến ngày`, `Số tiền <= Số dư khả dụng`).

---

## 3. Bảo vệ Nút bấm & Chống Gửi Trùng Giao dịch (`BTN-xx`)

- **Cơ chế Debounce & Khóa Nút Đang Xử lý:** Mọi nút kích hoạt lệnh thay đổi dữ liệu (`POST`, `PUT`, `PATCH`, `DELETE`) phải áp dụng debounce `300–500 ms` VÀ chuyển ngay sang trạng thái `Loading/Disabled` cho đến khi nhận phản hồi hoặc hết hạn timeout.
- **Vòng đời `Idempotency-Key` trên Giao diện:** Khởi tạo `Idempotency-Key` (`UUIDv4`) ngay khi mở bước xác nhận hoặc bấm gửi lần đầu. Giữ nguyên mã khóa này nếu người dùng bấm **"Thử lại"** sau lỗi mất mạng; chỉ sinh mã khóa mới khi người dùng chủ động sửa đổi dữ liệu đầu vào.
- **Hành động Nhạy cảm / Không thể Hoàn tác:** Các nút `Từ chối hồ sơ`, `Khóa tài khoản`, `Xóa` hoặc `Xác nhận chuyển tiền` bắt buộc qua hộp thoại xác nhận (nhập lý do bắt buộc với Ops) hoặc xác thực tăng cường OTP/Sinh trắc học.
