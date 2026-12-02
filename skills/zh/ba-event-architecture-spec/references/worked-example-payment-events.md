# 实战范例：电子钱包清结算领域事件（`DE-01`..`DE-02`）

- **`DE-01`（`payment.settled.v1`）：** 生产者 `payment-service` -> 主题 `fin.payments.v1`（分区键 `account_id`）-> 消费者 `ledger-service`、`notification-service`，经 Outbox 发布并按 `event_id` 幂等去重。
- **`DE-02`（`payment.reversed.v1`）：** 5 次指数退避后入 `fin.payments.v1.dlq`（留存 `14 天`）。
- **最终一致性 UX：** 余额页展示“结算确认中”直至读模型更新（`p95 < 1.5s`）。
