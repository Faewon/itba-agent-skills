# Worked Example: E-Wallet Payment Settlement Events (`DE-01`..`DE-02`)

- **`DE-01` (`payment.settled.v1`):** Producer `payment-service` -> Topic `fin.payments.v1` (Partition Key `account_id`) -> Consumers `ledger-service`, `notification-service`. Published via Transactional Outbox; consumers deduplicate on `event_id`.
- **`DE-02` (`payment.reversed.v1`):** Producer `payment-service` -> Topic `fin.payments.v1` (Partition Key `account_id`) -> Consumers `ledger-service`, `fraud-analytics`. Retry 5x exponential backoff -> `fin.payments.v1.dlq` (`14d` retention).
- **Eventual Consistency UX:** Wallet balance UI shows `Pending Settlement` badge until `payment.settled.v1` updates the read model (`p95 < 1.5s`).
