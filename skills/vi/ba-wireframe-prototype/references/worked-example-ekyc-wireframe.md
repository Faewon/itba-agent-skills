# Ví dụ Thực tế: Kịch bản Demo Wireframe Màn hình Hậu kiểm eKYC (`SCR-03`)

- **Mã màn hình:** `SCR-03` (`Ops Portal — Màn hình máy tính 1200px`)
- **Yêu cầu liên kết:** `FR-03`, `BR-03` (Nguyên tắc 4 mắt Maker–Checker), `API-03`
- **Kịch bản Bấm Chuyển 5 Trạng thái trong Buổi họp với Vận hành:**
  1. **`success` (Có dữ liệu):** Bên trái hiển thị ảnh CCCD + Liveness (`OCR 0.86`); bên phải hiển thị nút `[Xác minh - Verify]` bật cho `ROLE_OPS_MAKER` và nút `[Phê duyệt - Approve]` bị khóa mờ.
  2. **`empty` (Trống):** Hiển thị *"Hiện chưa có hồ sơ eKYC nào chờ thẩm định"* kèm nút `[Tải lại hàng đợi]`.
  3. **`loading` (Đang tải):** Khung skeleton trong lúc tải ảnh mã hóa qua pre-signed URL.
  4. **`error` (Báo lỗi):** Minh họa thông báo chặn `403 ERR_SOD_SELF_APPROVAL` khi người kiểm tra cố bấm tự duyệt và lỗi bắt buộc chọn `Mã lý do từ chối`.
  5. **`readonly` (Chỉ xem):** Khóa toàn bộ ô nhập sau khi duyệt, hiển thị rõ `Người kiểm tra`, `Người phê duyệt` và dấu thời gian `UTC+07:00`.
