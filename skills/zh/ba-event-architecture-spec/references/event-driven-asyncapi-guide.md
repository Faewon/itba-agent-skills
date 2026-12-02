# 参考指南：事件驱动架构、AsyncAPI 与 Outbox 模式

## 1. 领域事件命名与分区保序
- 事件采用**过去式**命名（`PaymentSettled`、`OrderCancelled`）。
- 强制以聚合根 ID（`order_id`、`account_id`）作为 `partition_key` 保证局部严格有序。

## 2. 可靠性契约
- **事务性发件箱（Outbox）：** 业务状态与 Outbox 记录在同一 ACID 事务提交。
- **消费者幂等：** 通过唯一索引 `(consumer_group, event_id)` 去重表安全忽略重复投递。
- **DLQ 与回放：** 指数退避重试 `5` 次后路由至 `<topic>.dlq`，修复后幂等回放。
- **最终一致性 UX：** 页面显式展示“处理中/待确认”状态并通过推送或轮询更新。
