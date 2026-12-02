# Ví dụ Thực tế: Luồng Sự kiện Thanh toán Ví Điện tử (`DE-01`..`DE-02`)

- **`DE-01` (`payment.settled.v1`):** Producer `payment-service` -> Topic `fin.payments.v1` (Partition Key `account_id`) -> Consumers `ledger-service`, `notification-service`. Phát qua Transactional Outbox; consumer khử trùng theo `event_id`.
- **`DE-02` (`payment.reversed.v1`):** Retry 5 lần backoff hàm mũ -> `fin.payments.v1.dlq` (lưu `14 ngày`).
- **Eventual Consistency UX:** Giao diện số dư hiển thị nhãn `Đang quyết toán` cho đến khi `payment.settled.v1` cập nhật read model (`p95 < 1.5s`).
