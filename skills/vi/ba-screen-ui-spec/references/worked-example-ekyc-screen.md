# Ví dụ Thực tế: `SCR-04` — Màn hình Kiểm tra Thông tin CCCD & Xác nhận Hồ sơ eKYC

Ví dụ hoàn chỉnh dưới đây minh họa Đặc tả Màn hình Mobile App (`SCR-04`) cho luồng mở tài khoản ngân hàng số eKYC đạt chuẩn kiểm định `validate_screen_spec.py`.

---

## 1. Thông tin Định danh & Truy vết Thượng nguồn
- **Mã & Tên màn hình:** `SCR-04` — Kiểm tra Kết quả Bóc tách CCCD & Xác nhận Mở Tài khoản
- **Kênh & Khung nhìn:** Ứng dụng Di động (`iOS 16+ / Android 12+`, khung nhìn `360x800` đến `430x932 pt`)
- **Đường dẫn (Deep Link):** `/onboarding/ekyc/review`
- **Liên kết thượng nguồn:** `UC-03` (Xác minh giấy tờ tùy thân), `SYS-02` & `SYS-03` (`SRS-EKYC-v1.0`), `BR-01` (Đủ `18` tuổi), `BR-03` (Ngưỡng OCR)
- **Tác nhân được phép truy cập:** Khách hàng cá nhân đang mở tài khoản (phiên ở trạng thái `OTP_VERIFIED`)

---

## 2. Sơ đồ Bố cục Wireframe ASCII

```text
+--------------------------------------------------------+
| [BTN-01: < Quay lại]  Xác nhận Thông tin     Bước 3/4  |
| [==================>                        ] 75%      |
+--------------------------------------------------------+
|  [Vùng Banner: Cảnh báo độ tin cậy OCR / Lỗi kết nối]  |
|                                                        |
|  +-----------------------+  +-----------------------+  |
|  | Ảnh mặt trước CCCD    |  | Ảnh khuôn mặt Liveness|  |
|  | [BTN-02: Chụp lại]    |  | Trạng thái: ĐẠT       |  |
|  +-----------------------+  +-----------------------+  |
|                                                        |
|  Số Căn cước công dân (CCCD) *                         |
|  [ FLD-01: 079095001234                         🔒 ]   |
|                                                        |
|  Họ và tên khai sinh *                                 |
|  [ FLD-02: NGUYỄN VĂN AN                           ]   |
|                                                        |
|  Ngày sinh *                 Giới tính *               |
|  [ FLD-03: 15/08/1995 📅 ]   [ FLD-04: Nam       v ]   |
|                                                        |
|  Địa chỉ thường trú *                                  |
|  [ FLD-05: 12 Lê Lợi, Phường Bến Nghé, Quận 1, HCM ]   |
|                                                        |
|  Mã giới thiệu (Không bắt buộc)                        |
|  [ FLD-06:                                         ]   |
|                                                        |
|  [x] [FLD-07] Tôi xác nhận thông tin khớp với CCCD gắn |
|      chip và đồng ý Điều khoản Mở tài khoản số.        |
+--------------------------------------------------------+
|  [       BTN-03: Xác nhận & Mở Tài khoản           ]   |
+--------------------------------------------------------+
```

---

## 3. Đặc tả 5 Trạng thái UI Bắt buộc (`SCR-04`)

1. **Trạng thái `Empty` (Trống / Chưa có dữ liệu OCR):**
   - Nếu truy cập thẳng đường dẫn `/onboarding/ekyc/review` khi phiên chưa hoàn tất bước chụp CCCD, hiển thị thẻ trạng thái trống *"Chưa có dữ liệu giấy tờ tùy thân"* kèm nút CTA duy nhất điều hướng về `SCR-02` (Chụp CCCD).
2. **Trạng thái `Loading` (Đang tải / Đang gửi xử lý):**
   - **Khi mở màn hình (`GET /v1/ekyc/sessions/{id}/ocr-result`):** Hiển thị khung xương Skeleton Shimmer tại 2 khung ảnh thu nhỏ và 6 trường nhập liệu; vô hiệu hóa `[BTN-03]`.
   - **Khi bấm gửi hồ sơ (`POST /v1/ekyc/submissions`):** Nút `[BTN-03]` hiển thị vòng xoay spinner kèm nhãn `"Đang xác thực & mở tài khoản..."`; khóa toàn bộ `[FLD-01..07]` và `[BTN-01..02]`; sau `12.000 ms` chưa nhận phản hồi sẽ chuyển sang trạng thái `Error` cho phép thử lại an toàn.
3. **Trạng thái `Populated / Success` (Có dữ liệu / Thành công):**
   - Tự động điền `[FLD-01..05]` từ kết quả AI OCR chuẩn hóa Unicode `NFC` chữ in hoa (`FLD-02`). Trường có độ tin cậy OCR `0.85 .. 0.89` gắn nhãn vàng *"Vui lòng kiểm tra kỹ ký tự nhận diện"*. Khi nhận `HTTP 201` (`APPROVED_TIER_2`), chuyển thẳng sang `SCR-05` (Kích hoạt thành công).
4. **Trạng thái `Error` (Lỗi trường nhập, Từ chối nghiệp vụ & Mất mạng):**
   - **Lỗi trường nhập liệu:** Tô viền đỏ `#D92D20`, hiển thị câu thông báo lỗi cụ thể ngay dưới `[FLD-xx]` và cuộn tới trường lỗi đầu tiên. Giữ nguyên 100% nội dung khách hàng vừa chỉnh sửa.
   - **Lỗi từ chối nghiệp vụ (`HTTP 422 EKYC_UNDERAGE`):** Hiển thị hộp thoại thông báo quy định đủ `18` tuổi (`BR-01`) kèm nút quay về Trang chủ.
   - **Lỗi mạng / Timeout (`HTTP 503 / 504 / Offline`):** Hiện thanh cảnh báo đầu trang *"Kết nối gián đoạn. Dữ liệu của bạn vẫn được lưu — bấm Thử lại."* (tái sử dụng `Idempotency-Key` hiện tại).
5. **Trạng thái `Disabled / Read-Only` (Vô hiệu hóa / Chỉ đọc):**
   - Trường `[FLD-01]` (Số CCCD) luôn ở chế độ `Chỉ đọc (Read-Only)` (không cho phép tự gõ sửa tay nhằm chống gian lận tráo số CCCD; nếu AI đọc sai, khách bắt buộc bấm `[BTN-02: Chụp lại]`).
   - Khi hồ sơ đã chuyển sang `MANUAL_REVIEW` hoặc `APPROVED_TIER_2`, toàn bộ biểu mẫu khóa `Chỉ đọc` và ẩn `[BTN-03]`.

---

## 4. Ma trận Kiểm tra Trường Dữ liệu (`FLD-xx`)

| Mã Trường | Nhãn Hiển thị | Điều khiển | Kiểu | Bắt buộc | Độ dài Min/Max | Regex / Định dạng | Mặc định / Che giấu | Quy tắc Chỉnh sửa | Thông báo lỗi Inline |
| :-: | :--- | :--- | :---: | :---: | :---: | :--- | :--- | :--- | :--- |
| `FLD-01` | Số Căn cước công dân | Text Input (Khóa) | Digits | Có | `12..12` ký tự | `^\d{12}$` | Giá trị OCR; che `********1234` khi ẩn ứng dụng xuống nền | Chỉ đọc (thay đổi qua `BTN-02` Chụp lại) | `"Không đọc rõ số CCCD 12 số. Vui lòng chụp lại mặt trước CCCD."` |
| `FLD-02` | Họ và tên khai sinh | Text Input | String | Có | `2..100` ký tự | Chữ cái tiếng Việt Unicode NFC + khoảng trắng `^[\p{L}\s'.-]{2,100}$` (`trim()`, tự viết hoa) | `full_name` từ OCR | Cho sửa khi `status = ID_UPLOADED` | `"Vui lòng nhập họ và tên hợp lệ (2–100 chữ cái, không chứa chữ số hoặc ký tự đặc biệt)."` |
| `FLD-03` | Ngày sinh | Date Picker | ISO Date | Có | Đúng `10` ký tự | `DD/MM/YYYY` (tuổi `>= 18` và `<= 100` tính theo ngày máy chủ) | `dob` từ OCR | Cho sửa khi `status = ID_UPLOADED` | `"Khách hàng phải đủ từ 18 tuổi trở lên tính đến ngày đăng ký."` |
| `FLD-04` | Giới tính | Select Dropdown | Enum | Có | `1` lựa chọn | `MALE \| FEMALE \| OTHER` | `gender` từ OCR | Cho sửa khi `status = ID_UPLOADED` | `"Vui lòng chọn giới tính."` |
| `FLD-05` | Địa chỉ thường trú | Multiline Textarea | String | Có | `10..255` ký tự | Chuỗi Unicode NFC in được, `trim()`, gộp khoảng trắng kép | `address` từ OCR | Cho sửa khi `status = ID_UPLOADED` | `"Vui lòng nhập đầy đủ địa chỉ thường trú (10–255 ký tự)."` |
| `FLD-06` | Mã giới thiệu | Text Input | String | Không | `0` hoặc `6..12` ký tự | `^[A-Z0-9]{6,12}$` (tự viết hoa) | Chuỗi rỗng `""` | Cho sửa khi `status = ID_UPLOADED` | `"Mã giới thiệu phải gồm 6–12 ký tự chữ hoặc số."` |
| `FLD-07` | Xác nhận & Đồng ý Điều khoản | Checkbox | Boolean | Có | `true` | Bắt buộc bằng `true` | `false` (mặc định bỏ tích — nghiêm cấm tích sẵn) | Cho sửa khi `status = ID_UPLOADED` | `"Vui lòng xác nhận thông tin cá nhân và đồng ý Điều khoản Mở tài khoản số."` |

---

## 5. Bảng Sự kiện & Hành động Nút bấm (`BTN-xx`)

| Mã Hành động | Thành phần & Nhãn | Sự kiện | Kiểm tra Tiền điều kiện Client | Chống Bấm Đúp (Debounce & Khóa nút) | Liên kết `UC-xx` / `API-xx` | Điều hướng / Phản hồi Sau Xử lý |
| :-: | :--- | :---: | :--- | :--- | :--- | :--- |
| `BTN-01` | Nút `< Quay lại` trên Header | Chạm | Nếu đã sửa `FLD-02..06`, bật hộp thoại xác nhận *"Hủy thay đổi chưa lưu?"* | Debounce `300 ms` | `UC-03` (Quay lại bước trước) | Điều hướng về `SCR-03` (Quay Liveness) |
| `BTN-02` | Nút phụ `Chụp lại` | Chạm | Kiểm tra số lượt chụp lại còn `> 0` (tối đa `3` lần/phiên) | Debounce `300 ms`; khóa nút khi đang xóa ảnh cũ | `API-02` (`DELETE /v1/ekyc/sessions/{id}/id-scan`) | Xóa bản nháp OCR và điều hướng về `SCR-02` |
| `BTN-03` | Nút chính `Xác nhận & Mở Tài khoản` | Chạm | Toàn bộ `FLD-01..07` hợp lệ (`FLD-07 == true`); đính kèm `Idempotency-Key` | Debounce `500 ms` + khóa nút quay spinner ngay lập tức tới khi API phản hồi | `UC-03`, `API-04` (`POST /v1/ekyc/submissions`) | `201 APPROVED` → `SCR-05`; `202 MANUAL_REVIEW` → `SCR-06`; `422/503` → trạng thái `Error` |
