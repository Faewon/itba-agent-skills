# Nguyên tắc Thiết kế Wireframe HTML Đơn sắc (Low-Fi) cho ITBA

## 1. Vì sao Wireframe Đơn sắc Hiệu quả hơn Mockup Màu khi Chốt Yêu cầu?
1. **Giữ trọng tâm vào Nghiệp vụ:** Khung xám-trắng ngăn buổi họp mất 40 phút bàn về màu nút bấm, thay vào đó soi ngay ra trường thiếu, luật bắt buộc và câu báo lỗi chưa rõ.
2. **Phơi bày Trạng thái Ngoại lệ Ngay trên Trình duyệt:** Bấm chuyển trực tiếp `[Trống]`, `[Đang tải]`, `[Báo lỗi]`, `[Chỉ xem]` khiến nhân viên vận hành lập tức đặt câu hỏi về tình huống timeout hoặc khóa quyền.
3. **Mở Offline 100%:** Một file `.html` duy nhất chứa sẵn `<style>` và `<script>` có thể gửi qua email và mở trên máy nội bộ ngân hàng bị chặn Internet.

## 2. Danh sách Kiểm tra Trước khi Demo Wireframe
- Mã màn hình `SCR-xx` và mã liên kết `FR-xx` / `BR-xx` hiển thị rõ trên khung chú thích.
- Đủ 5 nút chuyển trạng thái `data-state` (`success`, `empty`, `loading`, `error`, `readonly`).
- Dữ liệu mẫu thực tế (che PII `********1234`, định dạng tiền VND, đúng câu báo lỗi).
- Không chứa bất kỳ thẻ `<script src="http...">` hay `<link href="http...">` trỏ ra CDN ngoài.
