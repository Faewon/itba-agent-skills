# Tham khảo: Hướng dẫn Kiến trúc Hướng Sự kiện, AsyncAPI & Mẫu Outbox

## 1. Đặt tên Sự kiện & Phân vùng
- Đặt tên ở **thì quá khứ** (`PaymentSettled`, `OrderCancelled`), không dùng động từ mệnh lệnh.
- Luôn chọn `partition_key` theo khóa gốc thực thể (`order_id`, `account_id`) để đảm bảo thứ tự nghiêm ngặt.

## 2. Hợp đồng Độ tin cậy
- **Transactional Outbox:** Ghi trạng thái nghiệp vụ + bản ghi outbox trong cùng 1 giao dịch ACID.
- **Consumer Lũy đẳng (Idempotency):** Lưu `event_id` đã xử lý vào bảng có chỉ mục `UNIQUE` để bỏ qua tin nhắn gửi lặp.
- **DLQ & Replay:** Sau `5` lần thử lại backoff hàm mũ, đẩy sang `<topic>.dlq`, cảnh báo vận hành và replay lũy đẳng sau khi vá lỗi.
- **Eventual Consistency UX:** Hiển thị trạng thái `Đang xử lý / Chờ xác nhận` kèm tự động đồng bộ thay vì treo giao diện.
