# ĐẶC TẢ MÀN HÌNH & GIAO DIỆN NGƯỜI DÙNG (`SCR-xx`)

- **Mã & Tên Màn hình:** `SCR-01` — `<Tên Màn hình>`
- **Kênh & Khung nhìn:** `<Mobile iOS/Android | Web Responsive | Cổng Vận hành Ops Desktop 1440px>`
- **Đường dẫn Route / URL:** `</phan-he/duong-dan-man-hinh>`
- **Truy vết Thượng nguồn:** `UC-01`, `SYS-01`, `BR-01`
- **Vai trò Được phép Truy cập:** `<Khách hàng / Maker / Checker / Kiểm toán>`

---

## 1. Bố cục Wireframe Cấu trúc (ASCII)

```text
+--------------------------------------------------------------------+
| [BTN-01: < Quay lại]      <Tiêu đề Màn hình>      [Nhãn Trạng thái]|
+--------------------------------------------------------------------+
|  [Vùng Banner Thông báo / Cảnh báo Lỗi]                            |
|                                                                    |
|  <Nhãn Trường 1> *                  <Nhãn Trường 2 (VND)> *        |
|  [ FLD-01: Ô nhập văn bản       ]   [ FLD-02: Ô nhập số tiền    ]  |
|                                                                    |
|  <Nhãn Trường 3>                                                   |
|  [ FLD-03: Danh sách chọn (Dropdown)                         v ]   |
|                                                                    |
|  [ ] [FLD-04] <Ô tích xác nhận điều khoản / cam kết dữ liệu>       |
+--------------------------------------------------------------------+
|  [BTN-02: Đặt lại]                  [BTN-03: Nút Gửi Xác nhận CTA] |
+--------------------------------------------------------------------+
```

---

## 2. Năm Trạng thái Giao diện Bắt buộc (5 Mandatory UI States)

1. **Trạng thái `Empty` (Trống / Khởi tạo):**
   - Hiển thị giá trị mặc định ban đầu của biểu mẫu (`FLD-01..04`) hoặc minh họa danh sách rỗng kèm nút hành động chính khi có `0` bản ghi.
2. **Trạng thái `Loading` (Đang tải / Đang xử lý):**
   - Khi tải trang ban đầu hiển thị khung xương Skeleton Shimmer; khi bấm gửi lệnh `POST` khóa toàn bộ ô nhập và quay vòng xoay spinner trên `BTN-03` (`timeout = 10.000 ms`).
3. **Trạng thái `Populated / Success` (Có dữ liệu / Thành công):**
   - Định dạng số tiền có dấu phân cách hàng nghìn, thời gian `DD/MM/YYYY HH:mm` theo múi giờ địa phương và hiện thông báo thành công trước khi chuyển sang màn hình kế tiếp.
4. **Trạng thái `Error` (Lỗi trường nhập, Nghiệp vụ & Mất mạng):**
   - Giữ nguyên 100% dữ liệu người dùng vừa nhập; tô đỏ viền `FLD-xx` vi phạm kèm thông báo lỗi inline và cuộn tới lỗi đầu tiên; hiện thanh cảnh báo có nút Thử lại khi nhận `HTTP 503/504` hoặc mất kết nối.
5. **Trạng thái `Disabled / Read-Only` (Vô hiệu hóa / Chỉ đọc):**
   - Chuyển các điều khiển sang chế độ chỉ đọc và khóa nút `BTN-03` kèm chú giải Tooltip khi bản ghi đã chốt trạng thái hoặc vai trò không có quyền chỉnh sửa; mặc định che giấu dữ liệu PII (`********1234`).

---

## 3. Ma trận Kiểm tra Trường Dữ liệu (`FLD-xx`)

| Mã Trường | Nhãn Hiển thị | Điều khiển | Kiểu | Bắt buộc | Độ dài Min/Max | Regex / Định dạng | Mặc định / Che giấu | Quy tắc Chỉnh sửa | Thông báo lỗi Inline |
| :-: | :--- | :--- | :---: | :---: | :---: | :--- | :--- | :--- | :--- |
| `FLD-01` | Số tài khoản thụ hưởng | Text Input | Digits | Có | `8..19` ký tự | `^\d{8,19}$` (`trim()`, bỏ khoảng trắng) | Rỗng `""` | Cho sửa khi `DRAFT` | `"Vui lòng nhập số tài khoản hợp lệ từ 8 đến 19 chữ số."` |
| `FLD-02` | Số tiền chuyển (VND) | Numeric Input | Decimal | Có | `10.000 .. 100.000.000` | Số nguyên VND `^[1-9]\d{4,8}$` | Rỗng; tự tách phần nghìn `1.000.000` | Cho sửa khi `DRAFT` | `"Số tiền chuyển phải nằm trong khoảng 10.000 đến 100.000.000 VND."` |
| `FLD-03` | Phân loại giao dịch | Select Dropdown | Enum | Không | `1` lựa chọn | `LIVING \| BILL \| OTHER` | `OTHER` | Cho sửa khi `DRAFT` | `"Vui lòng chọn phân loại giao dịch hợp lệ."` |
| `FLD-04` | Xác nhận giao dịch | Checkbox | Boolean | Có | `true` | Bắt buộc bằng `true` | `false` (chưa tích) | Cho sửa khi `DRAFT` | `"Vui lòng xác nhận thông tin giao dịch trước khi tiếp tục."` |

---

## 4. Bảng Sự kiện & Hành động Nút bấm (`BTN-xx`)

| Mã Hành động | Nút bấm & Nhãn | Sự kiện | Kiểm tra Trước tại Client | Chống Bấm Đúp & Khóa Nút | Liên kết `UC-xx` / `API-xx` | Điều hướng / Phản hồi Giao diện |
| :-: | :--- | :---: | :--- | :--- | :--- | :--- |
| `BTN-01` | Nút `< Quay lại` | Chạm / Click | Hỏi xác nhận nếu biểu mẫu có thay đổi chưa lưu | Debounce `300 ms` | `UC-01` | Quay về màn hình trước đó |
| `BTN-02` | Nút phụ `Đặt lại` | Chạm / Click | Bật hộp thoại xác nhận xóa dữ liệu đang nhập | Debounce `300 ms` | Khôi phục state Client | Đưa biểu mẫu về trạng thái `Empty` |
| `BTN-03` | Nút chính `Tiếp tục` | Chạm / Click | Toàn bộ `FLD-01..04` hợp lệ; sinh và gắn `Idempotency-Key` | Debounce `500 ms` + khóa nút quay spinner tới khi API hoàn tất | `UC-01`, `API-01` (`POST /v1/transfers/prepare`) | `200 OK` → `SCR-02` (Xác thực OTP); `422/503` → trạng thái `Error` |

---

## 5. Ghi chú Khả năng Tiếp cận, Bảo mật & Nội dung Chờ Chốt
- **Bảo mật hiển thị:** Chặn chụp/quay màn hình hệ điều hành tại các bước nhập OTP và hiển thị CCCD; tự động che mờ thông tin nhạy cảm khi ứng dụng chuyển xuống chạy nền.
- **Mục chờ chốt nội dung:** `<Ghi nhận các câu chữ pháp lý hoặc đa ngôn ngữ đang chờ phê duyệt>`
