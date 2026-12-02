# Đặc tả Kiến trúc Hướng Sự kiện & Nhắn tin Bất đồng bộ

## 1. Danh mục Sự kiện Miền (`DE-xx`) & Bản đồ Topic
| Mã DE | Tên Sự kiện | Producer | Topic | Partition Key | Consumers |
| :-: | :--- | :--- | :--- | :-: | :--- |
| `DE-01` | `order.paid.v1` | `payment-service` | `commerce.orders.v1` | `order_id` | `fulfillment-service`, `notification-service` |
| `DE-02` | `order.cancelled.v1` | `order-service` | `commerce.orders.v1` | `order_id` | `inventory-service`, `notification-service` |

## 2. Hợp đồng Bao bì Sự kiện (AsyncAPI / JSON Schema)
- Trường bắt buộc: `event_id` (UUID v4), `event_type`, `schema_version` (`1.0.0`), `occurred_at` (ISO-8601 UTC), `correlation_id`, `payload`.

## 3. Đảm bảo Giao nhận, Transactional Outbox & Lũy đẳng
- **Phát hành:** Mẫu Transactional Outbox trong cùng giao dịch ACID của producer (không dual-write).
- **Giao nhận:** `at-least-once`; mọi consumer đảm bảo tính lũy đẳng (idempotency) qua bảng khử trùng `(consumer_group, event_id)`.

## 4. Chính sách Retry Backoff & Hàng đợi Thư chết (DLQ)
- Thử lại `5` lần theo hàm mũ (`1s, 4s, 16s, 64s, 256s`), sau đó chuyển sang `commerce.orders.v1.dlq` (lưu `14 ngày`).
- Cảnh báo trực chiến khi số tin DLQ `> 0` quá `5 phút`; replay bằng CLI sau khi khắc phục nguyên nhân gốc.

## 5. Xử lý Trải nghiệm Nhất quán Cuối cùng (Eventual Consistency UX)
- Sau khi thanh toán, giao diện hiển thị trạng thái `Pending / Đang xác nhận` và lắng nghe SSE/WebSocket (polling dự phòng mỗi `3s` trong `30s`) cho tới khi `DE-01` hoàn tất.
