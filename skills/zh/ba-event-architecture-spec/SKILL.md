---
name: ba-event-architecture-spec
description: >-
  适用于异步事件流集成设计。编写事件驱动架构（EDA）与
  Kafka/RabbitMQ/PubSub
  异步消息契约，涵盖领域事件目录（DE-xx）、生产者/消费者主题与分区键（Partition
  Key）映射、版本化 AsyncAPI/ JSON Schema 信封（event_id、occ
  urred_at、schema_version）、事务性发件箱（Outbox）与消费者幂等、死信
  队列（DLQ）重试回放手册及最终一致性 UX 规范。切勿用于同步 REST API（请用
  ba-api-integration-spec）。
license: MIT
compatibility: Designed for AI coding agents supporting the agentskills.io 5-component specification
metadata:
  author: itba-agent-skills
  version: "1.1.0"
  language: zh
  category: business-analysis
---

# 事件驱动架构与异步消息契约规格（`DE-xx`）

## 切勿使用本技能的场景
- 同步请求-响应 REST/Webhook 接口 -> 请用 `ba-api-integration-spec`。
- 关系型数据库 ERD 建模 -> 请用 `ba-erd-data-model`。
- 单实体状态机图 -> 请用 `ba-uml-state-activity`。

## 输入调研关卡
确认：(1) 消息中间件（Kafka、RabbitMQ、Pub/Sub），(2) 保序与分区键（`partition_key`）要求，(3) 投递语义（`at-least-once` + 消费者幂等），(4) DLQ 留存与回放 SLA。未明参数标注 `[待确认]`。

## 执行工作流
1. **编制领域事件目录（`DE-xx`）：** 使用过去式命名（`OrderPaid`），参照 [references/event-driven-asyncapi-guide.md](./references/event-driven-asyncapi-guide.md) 与 [assets/event-delivery-guarantees.json](./assets/event-delivery-guarantees.json) 映射生产者、消费者、主题与分区键。
2. **定义版本化信封与 Outbox 幂等：** 填充 [templates/event-architecture-template.md](./templates/event-architecture-template.md)，包含 `event_id`、`occurred_at`、`schema_version`、事务性发件箱与消费者去重表。
3. **规定重试退避、DLQ 回放与最终一致性 UX：** 参见 [references/worked-example-payment-events.md](./references/worked-example-payment-events.md)。
4. **确定性脚本校验：**
   ```bash
   python3 ./scripts/validate_event_spec.py <path/to/event-spec.md>
   ```

## Anti-Patterns 与业务红线
- **严禁数据库提交与消息发送双写（Dual-Write）：** 必须使用事务性发件箱（Transactional Outbox）或 CDC。
- **严禁假设精确一次投递而省略消费者幂等：** 必须基于 `event_id` 去重。
- **严禁缺失分区键（Partition Key）：** 否则同一实体事件乱序导致状态错乱。
- **严禁放任死信队列（DLQ）无人值守：** 必须明确告警阈值与幂等回放步骤。

## 预期交付物
1. 通过 [scripts/validate_event_spec.py](./scripts/validate_event_spec.py) 校验的事件驱动架构规格书（`DE-xx`）。
