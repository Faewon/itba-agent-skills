---
name: ba-event-architecture-spec
description: >-
  Specify Event-Driven Architecture (EDA), Kafka/RabbitMQ/PubSub asynchronous
  messaging contracts, Domain Events catalog (DE-xx), Producer/Consumer topic
  and partition key maps, AsyncAPI/JSON Schema envelopes (event_id, occurred_at,
  schema_version), Transactional Outbox and consumer idempotency, Dead-Letter
  Queue (DLQ) retry/replay runbooks, and Eventual Consistency UX rules. Use when
  designing async event streams or message broker integrations. Do NOT use for
  synchronous REST APIs (use ba-api-integration-spec) or ERDs (use ba-erd-data-model).
license: MIT
compatibility: Designed for AI coding agents supporting the agentskills.io 5-component specification
metadata:
  author: itba-agent-skills
  version: \"1.1.0\"
  language: en
  category: business-analysis
---

# Event-Driven Architecture & Async Messaging Specification (`DE-xx`)

## When NOT to Use This Skill
- For synchronous request-response REST/Webhook endpoints -> use `ba-api-integration-spec`.
- For relational database tables -> use `ba-erd-data-model`.
- For single-entity state transition diagrams -> use `ba-uml-state-activity`.

## Input Discovery Gate
Confirm: (1) message broker (Kafka, RabbitMQ, AWS SNS/SQS, GCP Pub/Sub), (2) ordering & partition key requirement, (3) delivery guarantee (`at-least-once` + idempotent consumer), and (4) DLQ retention & replay SLA. Mark missing facts `[TO BE CONFIRMED]`.

## Execution Workflow
1. **Catalog Domain Events (`DE-xx`):** Map every business state change to past-tense event names (`OrderPaid`, `KycApproved`), producers, consumers, topics, and partition keys using [references/event-driven-asyncapi-guide.md](./references/event-driven-asyncapi-guide.md) and [assets/event-delivery-guarantees.json](./assets/event-delivery-guarantees.json).
2. **Define Envelope Schema & Outbox Idempotency:** Populate [templates/event-architecture-template.md](./templates/event-architecture-template.md) with versioned JSON Schema envelopes (`event_id`, `occurred_at`, `schema_version`, `correlation_id`), Transactional Outbox publishing, and consumer deduplication.
3. **Specify Retry, DLQ Replay & Eventual Consistency UX:** Document exponential backoff, poison-pill DLQ routing & replay runbook, and user-facing eventual consistency states (see [references/worked-example-payment-events.md](./references/worked-example-payment-events.md)).
4. **Deterministic Validation Gate:**
   ```bash
   python3 ./scripts/validate_event_spec.py <path/to/event-spec.md>
   ```

## Anti-Patterns & Guardrails
- **NEVER rely on dual-write (DB commit + broker publish without Outbox):** always require Transactional Outbox or CDC to prevent lost/phantom events.
- **NEVER assume exactly-once delivery without consumer idempotency:** consumers MUST deduplicate on `event_id`.
- **NEVER omit Partition Key:** missing partition keys cause out-of-order state mutations for the same entity.
- **NEVER leave DLQ messages unmonitored:** specify alert threshold, retention, and replay procedure.

## Deliverables
1. Verified Event-Driven Architecture Spec (`DE-xx`) passing [scripts/validate_event_spec.py](./scripts/validate_event_spec.py).
