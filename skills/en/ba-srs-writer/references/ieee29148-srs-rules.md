# ISO/IEC/IEEE 29148 SRS Engineering Rules & Quality Checklist

This reference defines the engineering rules required to turn high-level Business Requirements (`BRD`) into a deterministic, testable **Software Requirements Specification (SRS)** or **Enterprise Functional Specification Document (FSD)**.

---

## 1. ISO/IEC/IEEE 29148 Quality Attributes for `SYS-xx`

Every atomic system requirement (`SYS-xx`) must satisfy six mandatory engineering criteria:

| Criterion | Engineering Rule | Bad Example (Reject) | Good Example (Accept) |
| :--- | :--- | :--- | :--- |
| **Atomic (Singular)** | One trigger, one cohesive system responsibility per `SYS-xx`. Avoid compound *"and also"* clauses mixing sync API logic with async batch logic. | *"The system validates OTP, opens the account, sends an email, and runs nightly AML."* | `SYS-04`: *"Upon valid OTP verification within 120s TTL (`FR-02`), the Onboarding Service transitions `kyc_application.status` from `OTP_PENDING` to `CIF_PROVISIONING`."* |
| **Unambiguous** | Zero subjective adjectives (*fast, appropriate, valid, user-friendly, seamless*). Every threshold cites an exact constant or `BR-xx`. | *"Reject low-confidence OCR scans."* | *"When OCR confidence on any mandatory ID field (`id_number`, `full_name`, `dob`) is `< 0.90` (`BR-03`), mark application `MANUAL_REVIEW_REQUIRED`."* |
| **Complete (All Paths)** | Explicitly specify Nominal Output, Validation Failure, Downstream Timeout, and Duplicate Request behavior. | *"Call Core Banking to create CIF."* | *"Invoke Core Banking `POST /cif` (`EXT-01`, timeout `5,000 ms`); on `HTTP 504`, enqueue to `cif-retry-queue` while holding application in `PENDING_CORE`."* |
| **Verifiable** | QA can write an automated integration test asserting exact HTTP status, state transition, or persisted value. | *"Ensure account balances stay consistent."* | *"Concurrent debit requests on the same `wallet_id` acquire pessimistic row lock (`FOR UPDATE NOWAIT`) or serialize via ledger sequence so `available_balance >= 0` holds invariant."* |
| **Traceable** | Bidirectional link: `OBJ-xx` → `FR-xx` / `BR-xx` → `SYS-xx` → `TC-xx` (Test Case). | `SYS-19` with no parent `FR-xx`. | `SYS-19` (`Traces to: FR-06, BR-08`). |
| **Design-Independent (Boundary)** | Specify *observable system behavior, invariants, and external contracts*, not internal class names or UI CSS colors. | *"Use React Redux Toolkit slice `kycSlice.ts`."* | *"Persist eKYC step progress server-side after each completed step so session resumption restores state within 24 hours (`FR-04`)."* |

---

## 2. System Context & External Interface Specification (`EXT-xx`)

Every SRS Section 2 must establish a crisp **System Boundary**:
1. **In-Scope System Under Specification (SUS):** Services/modules owned and deployed by the delivery team.
2. **External Actors & Partner Systems (`EXT-xx`):** Third-party SaaS, legacy Core Banking/ERP, payment rails (NAPAS, Visa/Mastercard, VietQR), notification gateways (ZNS/SMS/SMTP), and regulatory sandboxes.
3. **Mandatory Interface Attributes per `EXT-xx`:**
   - **Direction & Trigger:** `Inbound Webhook`, `Outbound Sync REST`, `Outbound SFTP Batch`, `Event Stream`.
   - **Security & Trust Boundary:** `mTLS 1.3`, `OAuth 2.0 Client Credentials`, `HMAC-SHA256` signature verification, IP allowlisting.
   - **SLA & Failure Containment:** Connection timeout, read timeout, circuit-breaker trip threshold (e.g., 50% error rate over 20 requests for 30s), and fallback behavior (fail-closed for AML/Auth vs. fail-queued for notifications).

---

## 3. Decision Tables & Deterministic Calculation Formulas

### 3.1. Decision Table Completeness Rule
When business logic depends on `N` boolean/enumerated conditions (`N >= 2`), check that `2^N` combinations (or explicitly collapsed *"don't-care `-`"* rules) are covered with **zero overlapping contradictions** and **zero unhandled gaps**.

Example — **Tiered eKYC Onboarding Routing Decision Table**:

| Rule ID | OCR Confidence `>= 0.90` | Liveness Score `>= 0.85` | AML Watchlist Hit | Resulting `kyc_status` | Daily Limit Tier | SLA / Next Action |
| :-: | :-: | :-: | :-: | :--- | :--- | :--- |
| `R1` | Yes | Yes | No | `APPROVED_TIER_2` | `100,000,000 VND` | Auto-provision CIF immediately |
| `R2` | Yes | `0.70 .. 0.84` | No | `MANUAL_REVIEW` | `0 VND` (Blocked) | Route to Ops Queue (`SLA <= 4h`) |
| `R3` | `< 0.90` | `>= 0.70` | No | `RESUBMIT_ID` | `0 VND` (Blocked) | Prompt customer re-capture (max 3x) |
| `R4` | Any (`-`) | `< 0.70` | No | `REJECTED_SPOOF` | `0 VND` (Blocked) | Lock eKYC retry for 24 hours + Security Log |
| `R5` | Any (`-`) | Any (`-`) | **Yes** | `COMPLIANCE_HOLD` | `0 VND` (Blocked) | Silent hold; alert AML Officer (`EVT-09`); never tip off applicant |

### 3.2. Financial Calculation & Rounding Specification
Every fee, interest, FX conversion, VAT, or rebate formula in the SRS must specify:
1. **Exact Formula with Named Variables:**
   $$\text{DailyInterest} = \frac{\text{EndOfDayPrincipal} \times \text{AnnualRate}}{365}$$
2. **Day-Count Convention:** `Actual/365 Fixed`, `Actual/360`, or `30/360`.
3. **Intermediate vs. Settlement Scale:**
   - Intermediate accrual calculation precision: `DECIMAL(19, 6)`
   - Settled ledger posting precision: `DECIMAL(19, 0)` for `VND`/`JPY`; `DECIMAL(19, 2)` for `USD`/`EUR`/`SGD` (stored in `DECIMAL(19, 4)` column).
4. **Rounding Mode:** `ROUND_HALF_UP` (standard retail fee/VAT in Vietnam) vs. `ROUND_HALF_EVEN` (banker's rounding for interbank FX splits).
5. **Minimum / Maximum Cap Order of Operations:** Specify whether `min_fee` / `max_fee` applies *before* or *after* VAT (`10%` / `8%`).

---

## 4. Batch, Cron & Reconciliation Jobs (`CRON-xx`)

Background jobs are the #1 source of production silent failures and duplicate financial postings when underspecified in an SRS. Every `CRON-xx` specification MUST declare all 7 fields:

1. **Job ID & Upstream `FR-xx`:** e.g., `CRON-01` → `FR-08`.
2. **Schedule & Timezone:** Cron expression (`0 15 23 * * *`) + explicit IANA timezone (`Asia/Ho_Chi_Minh` or `UTC`). Specify holiday/weekend execution behavior.
3. **Cut-Off Window & Watermark Query:** Exact half-open interval `[T_prev_cutoff, T_cutoff)` based on immutable server commit timestamp (`settled_at`), never mutable `updated_at`.
4. **Concurrency Lock:** Mechanism preventing overlapping runs when node `A` runs slow or multiple Kubernetes replicas run simultaneously (e.g., PostgreSQL advisory lock `pg_try_advisory_lock(880101)` or Redis lease lock with fencing token).
5. **Chunking & Memory Bound:** Page/batch size (e.g., `1,000 rows/chunk` using keyset pagination `WHERE id > :last_id ORDER BY id ASC LIMIT 1000` — never `OFFSET` on million-row tables).
6. **Idempotency & Crash Recovery:** Deterministic batch key (`recon_date + tx_id` unique constraint) so restarting a failed job at chunk 42/100 safely skips chunks 1–41 without double-crediting.
7. **Retry, Dead-Letter & Ops Alerting:** Retry count/backoff (e.g., `3 retries`, exponential `1m / 5m / 15m`), failed-row quarantine table (`batch_recon_exceptions`), and PagerDuty/Ops alert if job exceeds max duration (`> 30 min`) or mismatch count `> 0`.

---

## 5. Session, Concurrency & Quantified NFR Checklist

- **Session Lifecycle:** Access token TTL (`15 min`), refresh token rotation TTL (`7 days`), absolute session cap (`24 hours`), forced revocation upon password/PIN reset or fraud lock.
- **Concurrency & Idempotency:**
  - Client-supplied `Idempotency-Key` (`UUIDv4`, cached `24h`) on all state-mutating `POST` requests.
  - Optimistic locking (`version INT NOT NULL`) on configuration/profile updates (`HTTP 409 Conflict` on stale write).
  - Pessimistic locking or serialized ledger append on wallet/inventory debits.
- **Disaster Recovery & Availability (`NFR-xx`):**
  - **Availability:** Monthly uptime `%` excluding pre-announced maintenance windows (e.g., `>= 99.95%`, max `21.9 min` unplanned downtime/month).
  - **`RTO` (Recovery Time Objective):** Maximum tolerable elapsed time to restore service after a zone/region outage (e.g., `RTO <= 15 minutes` for Tier-1 Payment/eKYC).
  - **`RPO` (Recovery Point Objective):** Maximum tolerable data loss window measured in time (e.g., `RPO = 0 seconds` synchronous standby for ledger transactions; `RPO <= 5 minutes` for analytics replicas).
