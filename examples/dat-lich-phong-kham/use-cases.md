# Đặc tả Use Case & User Stories — Đặt lịch Phòng khám Medi

## UC-01: Giữ chỗ & Xác nhận Đặt lịch Khám
- **Mã liên kết:** `FR-01`, `BR-01`
- **Tác nhân chính:** Bệnh nhân · **Tác nhân phụ:** Cổng SMS Nhắc lịch
- **Sự kiện kích hoạt (Trigger):** Bệnh nhân bấm chọn một khung giờ còn trống của bác sĩ.
- **Điều kiện tiên quyết (Pre-Condition):** Khung giờ ở trạng thái `AVAILABLE` và thuộc ngày khám tương lai.
- **Hậu điều kiện (Post-Condition):** Lịch hẹn chuyển `Confirmed`, gửi SMS xác nhận; nếu quá `5 phút` chưa xác nhận thì nhả slot về `AVAILABLE`.
- **Luồng chính:** 1. Hệ thống khóa nguyên tử slot trong `5 phút` (`HoldLocked`) → 2. Bệnh nhân điền thông tin & bấm Xác nhận → 3. Hệ thống lưu lịch hẹn `Confirmed` và gửi SMS.
- **Luồng ngoại lệ:** `1a.` Hai bệnh nhân bấm cùng lúc → người thứ hai nhận mã lỗi `409 ERR_SLOT_ALREADY_LOCKED` (`BR-01`).

## UC-02: Hủy / Đổi Lịch hẹn Trực tuyến
- **Mã liên kết:** `FR-02`, `BR-02`
- **Tác nhân chính:** Bệnh nhân
- **Sự kiện kích hoạt:** Bệnh nhân bấm nút *Hủy lịch* trên trang tra cứu mã đặt lịch.
- **Điều kiện tiên quyết:** Lịch hẹn đang ở trạng thái `Confirmed` và còn cách giờ khám `>= 120 phút` (`BR-02`).
- **Hậu điều kiện:** Lịch hẹn chuyển `Cancelled`, trả lại trạng thái `AVAILABLE` cho khung giờ.

## UC-03: Check-in Tại Quầy & Ghi nhận Hồ sơ Khám Phân quyền
- **Mã liên kết:** `FR-03`, `BR-03`
- **Tác nhân chính:** Lễ tân, Bác sĩ
- **Sự kiện kích hoạt:** Bệnh nhân tới quầy cung cấp mã đặt lịch.
- **Điều kiện tiên quyết:** Lịch hẹn ở trạng thái `Confirmed`; người dùng đã đăng nhập đúng vai trò RBAC (`BR-03`).
- **Hậu điều kiện:** Lễ tân chuyển lịch sang `CheckedIn`; Bác sĩ hoàn tất khám chuyển `Completed` và lưu `medical_record` bảo mật.

## User Stories Liên kết
- `US-01` (`FR-01`, `BR-01`): Là Bệnh nhân, tôi muốn giữ khung giờ bác sĩ trong 5 phút để không bị người khác đặt trùng khi đang nhập thông tin.
- `US-02` (`FR-02`, `BR-02`): Là Bệnh nhân, tôi muốn tự hủy lịch trước giờ khám 2 tiếng để nhường chỗ cho bệnh nhân khác.
- `US-03` (`FR-03`, `BR-03`): Là Bác sĩ, tôi muốn ghi nhận chẩn đoán riêng tư mà Lễ tân không thể truy cập để tuân thủ bảo mật bệnh án.
