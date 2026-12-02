# Event-Driven Architecture & Async Messaging Specification

## 1. Domain Events Catalog (`DE-xx`) & Topic Map
| Event ID | Event Name | Producer | Topic | Partition Key | Consumers |
| :-: | :--- | :--- | :--- | :-: | :--- |
| `DE-01` | `order.paid.v1` | `payment-service` | `commerce.orders.v1` | `order_id` | `fulfillment-service`, `notification-service` |
| `DE-02` | `order.cancelled.v1` | `order-service` | `commerce.orders.v1` | `order_id` | `inventory-service`, `notification-service` |

## 2. Versioned Event Envelope Contract (AsyncAPI / JSON Schema)
- Mandatory envelope fields: `event_id` (UUID v4), `event_type`, `schema_version` (`1.0.0`), `occurred_at` (ISO-8601 UTC), `correlation_id`, `payload`.
- Backward-compatible schema evolution enforced via Schema Registry; breaking changes increment topic major version (`v2`).

## 3. Delivery Guarantee, Transactional Outbox & Idempotency
- **Publishing:** Transactional Outbox pattern inside the producer ACID transaction (zero dual-write).
- **Delivery:** `at-least-once` delivery; every consumer enforces idempotency via unique `(consumer_group, event_id)` deduplication table.

## 4. Retry Backoff & Dead-Letter Queue (DLQ) Replay Runbook
- Exponential backoff: `5` attempts (`1s, 4s, 16s, 64s, 256s`), then route to `commerce.orders.v1.dlq` (`14 days` retention).
- Alert Ops when DLQ depth `> 0` for `5 minutes`; replay via idempotent DLQ consumer CLI after root cause fix.

## 5. Eventual Consistency UX Handling
- After checkout submission, UI renders `Pending Payment Confirmation` state and subscribes to SSE/WebSocket (fallback polling every `3s` up to `30s`) until `DE-01` is projected.
