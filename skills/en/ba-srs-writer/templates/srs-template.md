# SOFTWARE REQUIREMENTS SPECIFICATION (SRS / ENTERPRISE FSD)

- **Project / System Name:** `<System Name>`
- **Document ID & Version:** `SRS-<MODULE>-v1.0`
- **Date:** `<YYYY-MM-DD>`
- **Author (ITBA):** `<Author Name>`
- **Upstream Baseline:** `<BRD Document ID & Version>`

---

## 1. Purpose, Scope & Traceability Overview
- **System Purpose:** Define deterministic system-level functional behaviors (`SYS-xx`), external integration boundaries (`EXT-xx`), calculation rules, scheduled batch jobs (`CRON-xx`), and recovery SLAs (`NFR-xx`).
- **In-Scope Modules:** `<Customer API / Back-Office Ops Service / Batch Worker>`
- **Out-of-Scope:** `<Downstream Core Ledger internal accounting, UI visual styling>`

---

## 2. System Context & External Interfaces (`EXT-xx`)

| Interface ID | External System | Direction | Protocol & Auth | Timeout & Rate Limit | Failure / Fallback Behavior |
| :-: | :--- | :---: | :--- | :--- | :--- |
| `EXT-01` | `<Core Banking / Payment Gateway>` | Outbound Sync | `HTTPS REST` + `mTLS 1.3` | Connect `1,000 ms`, Read `5,000 ms`, `200 RPS` | Circuit breaker opens at `50%` error rate (`30s`); hold state `PENDING_SYNC` |
| `EXT-02` | `<Notification Hub>` | Outbound Async | `Kafka / Webhook` + `HMAC-SHA256` | Publish timeout `2,000 ms` | Transactional outbox relay with exponential backoff |

---

## 3. Functional System Specifications (`SYS-xx`)

| SYS ID | Upstream `FR-xx` / `BR-xx` | Trigger & Preconditions | Deterministic System Processing | Postconditions & Exception Codes |
| :-: | :---: | :--- | :--- | :--- |
| `SYS-01` | `FR-01`, `BR-01` | Authenticated client sends `POST /v1/orders` with valid `Idempotency-Key`. | Validate payload schema, verify account status `ACTIVE`, reserve balance using row lock, and persist transaction record. | Status = `RESERVED` (`HTTP 201`); return `HTTP 409` on duplicate conflict or `HTTP 422` on insufficient funds. |
| `SYS-02` | `FR-02`, `BR-02` | Reserved transaction receives settlement callback or synchronous confirmation from `EXT-01`. | Verify `HMAC-SHA256` signature, enforce state transition `RESERVED -> SETTLED`, and write outbox event `EVT-01`. | Ledger posted atomically; invalid signature returns `HTTP 401` and logs security event. |

---

## 4. Decision Tables & Calculation Formulas

### 4.1. Business Decision Table
| Rule ID | Condition A (`Amount <= Limit`) | Condition B (`Risk Tier`) | System Action | Resulting Status | Error / Reason Code |
| :-: | :-: | :-: | :--- | :--- | :--- |
| `R1` | Yes | `LOW` | Execute straight-through processing | `APPROVED` | `NONE` |
| `R2` | Yes | `MEDIUM` | Require step-up OTP / biometric challenge | `STEP_UP_REQUIRED` | `AUTH_STEP_UP_01` |
| `R3` | No | Any | Reject request immediately | `REJECTED_LIMIT` | `LIMIT_EXCEEDED_02` |

### 4.2. Financial Calculation & Rounding Rules
- **Formula:** `NetFee = ROUND_HALF_UP(TransactionAmount * FeeRate, 0)` (for `VND`) or `DECIMAL(19,4)` storage scale.
- **Data Type Invariant:** Intermediate math uses `DECIMAL(19,6)`; persisted monetary columns use `DECIMAL(19,4)`. `FLOAT` and `DOUBLE` are prohibited.

---

## 5. Batch, Cron & Reconciliation Jobs (`CRON-xx`)

| Job ID | Linked `FR-xx` | Schedule & Timezone | Cut-Off Window | Lock & Idempotency | Retry, DLQ & Alert Policy |
| :-: | :---: | :--- | :--- | :--- | :--- |
| `CRON-01` | `FR-03` | `0 30 23 * * *` (`Asia/Ho_Chi_Minh`) | `[D-1 23:30:00+07, D 23:30:00+07)` on `settled_at` | Distributed advisory lock `pg_try_advisory_lock(700101)` + unique `(batch_date, tx_id)` keyset chunks of `1,000` | Retry `3` times with exponential backoff (`1m`, `5m`, `15m`); quarantine poison records to DLQ table and send PagerDuty `P2` alert on mismatch or timeout `> 30 min`. |

---

## 6. Session, Concurrency & Idempotency Rules
- **Session Policy:** Access JWT `TTL = 15 min`, Refresh Token `TTL = 7 days` with single-use rotation.
- **Idempotency:** Mandatory `Idempotency-Key` (`UUIDv4`, `24h` retention) on all state-changing `POST` endpoints.
- **Concurrency Control:** Pessimistic lock (`SELECT ... FOR UPDATE NOWAIT`) on balance mutation; optimistic `version` check on configuration records.

---

## 7. Quantified Non-Functional Requirements (`NFR-xx`)

| NFR ID | Category | Quantified Target Metric | Verification Method |
| :-: | :---: | :--- | :--- |
| `NFR-01` | Latency & Throughput | Core API `p95 <= 500 ms`, `p99 <= 1,000 ms` sustained at `300 TPS` (`3,000 CCU`). | Automated k6 performance suite |
| `NFR-02` | Availability | Monthly uptime `>= 99.95%` excluding scheduled maintenance windows. | Synthetic uptime probes (`15s` interval) |
| `NFR-03` | Disaster Recovery (`RTO` / `RPO`) | `RTO <= 15 minutes` automated multi-AZ failover; `RPO = 0 seconds` synchronous DB replication (`RPO <= 5 minutes` async object storage). | Semi-annual DR failover exercise |
| `NFR-04` | Security & Compliance | `TLS 1.3` in transit, `AES-256-GCM` at rest for PII, immutable WORM audit logs retained `10 years`. | Security architecture & DAST gate |

---

## 8. Open Questions & Pending Sign-Offs
- `<Pending stakeholder confirmation item 1 — mark unresolved discovery gaps if drafting before final sign-off>`
