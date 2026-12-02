# 事件驱动架构与异步消息契约规格书

## 1. 领域事件目录（`DE-xx`）与主题映射
| 事件编号 | 事件名称 | 生产者 | 主题（Topic） | 分区键（Partition Key） | 消费者 |
| :-: | :--- | :--- | :--- | :-: | :--- |
| `DE-01` | `order.paid.v1` | `payment-service` | `commerce.orders.v1` | `order_id` | `fulfillment-service`, `notification-service` |
| `DE-02` | `order.cancelled.v1` | `order-service` | `commerce.orders.v1` | `order_id` | `inventory-service`, `notification-service` |

## 2. 版本化事件信封（AsyncAPI / JSON Schema）
- 必填字段：`event_id`（UUID v4）、`event_type`、`schema_version`（`1.0.0`）、`occurred_at`（ISO-8601 UTC）、`correlation_id`、`payload`。

## 3. 投递保障、事务性发件箱（Outbox）与幂等性
- **发布机制：** 生产者 ACID 事务内写入 Transactional Outbox，杜绝双写丢失。
- **投递语义：** `at-least-once`；消费者通过 `(consumer_group, event_id)` 唯一表实现幂等去重。

## 4. 指数退避重试与死信队列（DLQ）回放手册
- 指数退避重试 `5` 次（`1s, 4s, 16s, 64s, 256s`），失败后路由至 `commerce.orders.v1.dlq`（保留 `14 天`）。
- DLQ 积压 `> 0` 超过 `5 分钟` 触发值班告警，修复根因后执行幂等回放。

## 5. 最终一致性 UX 交互规范
- 支付提交后前端显示 `待确认 / 处理中` 状态，并通过 SSE/WebSocket（降级每 `3s` 轮询，上限 `30s`）等待 `DE-01` 落盘。
