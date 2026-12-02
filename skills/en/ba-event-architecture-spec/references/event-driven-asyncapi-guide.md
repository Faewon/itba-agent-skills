# Reference: Event-Driven Architecture, AsyncAPI & Outbox Pattern Guide

## 1. Domain Event Naming & Partitioning
- Name events in **past tense** (`PaymentSettled`, `OrderCancelled`), never imperative commands.
- Always key Kafka/broker partitions by the aggregate root ID (`order_id`, `account_id`) so events for the same entity arrive strictly in order.

## 2. Reliability Contract
- **Transactional Outbox:** Persist business state + outbox row in the same ACID database transaction; relay publishes asynchronously.
- **Consumer Idempotency:** Store processed `event_id` in a unique-indexed `processed_events` table so duplicate redeliveries are safely ignored.
- **DLQ & Replay:** After `5` exponential-backoff retries, route poison messages to `<topic>.dlq`, page on-call, fix schema/bug, and replay idempotently.
- **Eventual Consistency UX:** Show explicit `Processing / Pending Confirmation` UI state with auto-poll or push update instead of blocking synchronously.
