# Event-Driven Architecture & Async Messaging Specification — Enterprise AI Support Copilot

- **Linked Requirements:** `FR-02`, `FR-03`, `BR-03`, `NFR-05`

## 1. Domain Events Catalog (`DE-xx`)
| Event ID | Topic Name | Producer | Consumers | Partition Key | Ordering Guarantee |
| :-: | :--- | :--- | :--- | :--- | :--- |
| `DE-01` | `support.message.answered.v1` | `copilot-orchestrator` | `eval-telemetry-svc`, `billing-meter-svc` | `session_id` | Strict FIFO per session |
| `DE-02` | `support.session.escalated.v1` | `copilot-orchestrator` | `hitl-routing-svc`, `crm-ticket-svc` | `session_id` | Strict FIFO per session |
| `DE-03` | `privacy.dsar.erasure-requested.v1` | `privacy-portal-svc` | `chat-store-svc`, `vector-index-svc`, `audit-svc` | `customer_id` | Strict FIFO per customer |

## 2. Versioned Event Envelope (JSON Schema)
```json
{
  "event_id": "0193c9c0-7a8e-7000-8000-000000000101",
  "event_type": "support.session.escalated.v1",
  "schema_version": "1.0.0",
  "occurred_at": "2026-12-03T01:30:00Z",
  "correlation_id": "corr-99812",
  "tenant_id": "tenant-acme",
  "partition_key": "sess-4421",
  "payload": {
    "session_id": "sess-4421",
    "reason_code": "LOW_RETRIEVAL_CONFIDENCE",
    "confidence_score": 0.61
  }
}
```

## 3. Transactional Outbox & Consumer Idempotency
- **Delivery Guarantee:** At-least-once delivery via **Transactional Outbox** (`outbox_events` table committed atomically with session state in PostgreSQL, relayed to Kafka by CDC connector).
- **Consumer Idempotency (`BR-03`):** Every consumer maintains a `processed_events(event_id PRIMARY KEY, processed_at)` table inside the same DB transaction so duplicate deliveries are safely ignored without creating duplicate CRM tickets.

## 4. Retry Backoff & Dead-Letter Queue (DLQ) Policy
- **Transient Failures:** Exponential retry backoff (`3` attempts: `1s -> 4s -> 16s`) for `5xx` / timeout errors.
- **Poison-Pill Routing:** After `3` failed attempts or schema deserialization error, route to `<topic>.dlq` with original headers, error stack, and `failed_at`, firing a P2 Ops alert (`lag > 5s` or `DLQ count > 0`).
- **DLQ Replay Runbook:** On-call engineer fixes consumer bug or schema mapping, then runs idempotent replay CLI bounded by `event_id` range.

## 5. Eventual Consistency UX Handling
- **Customer Chat UI:** Immediately renders `"Connecting you to a specialist (Ticket Pending)..."` spinner upon `FR-02` escalation trigger and updates to assigned agent name via SSE/polling once `hitl-routing-svc` consumes `DE-02` (`p95 <= 5s`).
- **Timeout Fallback:** If no agent acknowledgment arrives within `30s`, UI displays fallback confirmation with ticket reference ID and email follow-up SLA.
