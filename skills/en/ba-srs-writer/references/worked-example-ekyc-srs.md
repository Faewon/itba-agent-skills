# Worked Example: Digital Banking Retail eKYC Onboarding SRS (v1.0)

This concrete FinTech example demonstrates how `ba-srs-writer` transforms upstream `BRD` artifacts (`FR-01..FR-05`, `BR-01..BR-04`) into an engineering-ready ISO/IEC/IEEE 29148 SRS passing `validate_srs_doc.py`.

---

## 1. Document Control & Upstream Traceability
- **System Name:** Retail Digital Onboarding & Tier-2 Wallet Activation (`eKYC-Core`)
- **Version:** `1.0.0`
- **Upstream Baseline:** `BRD-EKYC-2026 v1.2` (`FR-01`..`FR-05`, `BR-01`..`BR-04`)

## 2. System Context & External Interfaces

### 2.1. System Boundary Summary
`eKYC-Core` orchestrates citizen ID capture, AI OCR/Liveness verification, AML watchlist screening, Core Banking CIF creation, and nightly NAPAS/Core reconciliation. Mobile UI rendering and Core Banking ledger accounting remain outside `eKYC-Core` internal storage boundaries.

### 2.2. External Interface Catalog (`EXT-xx`)
| Interface ID | Partner System | Direction | Protocol & Auth | Timeout & Circuit Breaker | Failure Containment |
| :-: | :--- | :---: | :--- | :--- | :--- |
| `EXT-01` | AI Vision OCR & Liveness Engine | Outbound Sync | `HTTPS REST` + `mTLS 1.3` | Connect `1s`, Read `4s`; trip at `50%` errors / `20` calls (`30s` open) | Return `503 EKYC_PROVIDER_BUSY`; allow user retry after `15s` |
| `EXT-02` | AML / Sanctions Screening Engine | Outbound Sync | `gRPC` + `OAuth2 Client Credentials` | Read `2s`; **Fail-Closed** | Hold application in `COMPLIANCE_PENDING`; never auto-approve |
| `EXT-03` | Core Banking CIF Service (`T24`) | Outbound Sync | `HTTPS REST` + `HMAC-SHA256` + `Idempotency-Key` | Connect `1s`, Read `5s` | Enqueue async provisioning retry (`max 5` attempts); preserve `PENDING_CORE` |
| `EXT-04` | Multi-Channel Notification Hub | Outbound Async | `Kafka` topic `ekyc.events.v1` | Producer ack `all`, retry `3` | Outbox table relay guarantees at-least-once event publication |

## 3. Functional System Specifications (`SYS-xx`)

| SYS ID | Upstream Trace | Trigger & Precondition | Deterministic System Behavior | Postcondition & Error Handling |
| :-: | :-: | :--- | :--- | :--- |
| `SYS-01` | `FR-01`, `BR-01` | Customer submits phone number on `POST /v1/ekyc/sessions`; phone not bound to an active CIF. | Generate session `UUIDv7` (`TTL = 30 min`), issue 6-digit CSPRNG OTP (`TTL = 120s`, max `5` verify attempts), hash OTP with `HMAC-SHA256`, and publish `EVT-01` OTP dispatch event. | Session state = `OTP_SENT`. If phone already owns active CIF, return `HTTP 409 EKYC_PHONE_EXISTS`. After 5 wrong OTPs, lock phone for `30 min` (`HTTP 429`). |
| `SYS-02` | `FR-02`, `BR-02` | Authenticated `OTP_VERIFIED` session uploads front/back chip-based ID card + liveness video (`<= 8 MB`). | Verify SHA-256 checksum, strip EXIF GPS metadata, store encrypted object (`AES-256-GCM`), invoke `EXT-01` OCR + Liveness, and compute age as of current `Asia/Ho_Chi_Minh` date. | If age `< 18` (`BR-01`), transition to `REJECTED_UNDERAGE` (`HTTP 422`). Otherwise apply Section 4 Decision Table. |
| `SYS-03` | `FR-03`, `BR-03` | `SYS-02` passes age check and invokes `EXT-02` AML screening (`full_name`, `id_number`, `dob`). | Evaluate OCR confidence, Liveness score, duplicate `id_number_hash`, and AML hit flag atomically inside a single database transaction. | Persist `kyc_evaluations` record and route status to `APPROVED_TIER_2`, `MANUAL_REVIEW`, `RESUBMIT_ID`, `REJECTED_SPOOF`, or `COMPLIANCE_HOLD`. |
| `SYS-04` | `FR-04`, `BR-04` | Application enters `APPROVED_TIER_2` (auto or via Maker–Checker Ops approval). | Send `POST /v1/cif` (`EXT-03`) with `Idempotency-Key = kyc_application_id` and initial daily debit cap `100,000,000 VND`. | On `200 OK`, store `cif_number`, set status `ACTIVE`, emit `EVT-02`. On `504`, set `PENDING_CORE` for async outbox recovery. |
| `SYS-05` | `FR-05`, `BR-04` | EOD clock triggers scheduled CIF reconciliation (`CRON-01`). | Compare all `APPROVED_TIER_2` and `PENDING_CORE` applications within cut-off window against Core Banking EOD CIF extract. | Auto-heal stuck `PENDING_CORE` applications where CIF exists; raise Ops P2 alert on orphan mismatches. |

## 4. Decision Tables & Calculation Formulas

### 4.1. Onboarding Promotional Cashback & Stamp Fee Formula (`BR-04`)
- **Promotional Activation Bonus (`PromoCredit`):**
  $$\text{GrossBonus} = 50,000\text{ VND}, \quad \text{PITWithholding} = \text{ROUND\_HALF\_UP}(\text{GrossBonus} \times 0.00, 0) = 0\text{ VND}$$
  *(Personal Income Tax `10%` applies only when cumulative promotional payout in a calendar month exceeds `10,000,000 VND`: `PIT = ROUND_HALF_UP(GrossBonus * 0.10, 0)`).*
- **Precision & Storage Rule:** All VND amounts are calculated at intermediate scale `DECIMAL(19,4)` and posted as integer VND (`DECIMAL(19,0)`, `ROUND_HALF_UP`). `FLOAT`/`DOUBLE` types are strictly prohibited.

## 5. Batch & Cron Job Specifications (`CRON-xx`)

| Job ID | Trace | Cron Schedule & Timezone | Cut-Off Window | Lock & Idempotency | Retry, DLQ & Alert Policy |
| :-: | :-: | :--- | :--- | :--- | :--- |
| `CRON-01` | `FR-05`, `SYS-05` | `0 45 23 * * *` (`Asia/Ho_Chi_Minh`, runs daily incl. holidays) | Half-open window `[D 00:00:00+07, D 23:30:00+07)` on `updated_at` / `submitted_at` | PostgreSQL advisory lock `pg_try_advisory_lock(910001)` + unique `(recon_date, kyc_application_id)` key; keyset batch size `500` | Retry `3` times with exponential backoff (`2m`, `6m`, `18m`); write poison rows to `kyc_recon_dlq`; trigger PagerDuty `P2` alert if runtime `> 20 min` or unresolved discrepancy `>= 1`. |
| `CRON-02` | `FR-01`, `SYS-01` | `0 */15 * * * *` (`UTC`, every 15 minutes) | Expired sessions where `status IN ('OTP_SENT','ID_UPLOADED') AND expires_at < NOW() - INTERVAL '5 minutes'` | `SELECT id FROM kyc_sessions ... FOR UPDATE SKIP LOCKED LIMIT 1000`; idempotent transition to `EXPIRED` | Retry `2` times (`30s` backoff) on DB lock timeout; alert `#ekyc-ops` Slack webhook if backlog exceeds `10,000` stale sessions. |

## 6. Session, Concurrency & Idempotency Controls
- **Single Active Onboarding Device:** Logging in on device B invalidates active onboarding JWT on device A (`session_epoch` increment).
- **Duplicate ID Prevention:** Unique partial index on `id_number_hmac` where `status IN ('ACTIVE', 'PENDING_CORE', 'MANUAL_REVIEW', 'COMPLIANCE_HOLD')` prevents race-condition double account opening from simultaneous submissions.

## 7. Quantified Non-Functional Requirements (`NFR-xx`)

| NFR ID | Category | Quantified Target Metric | Verification Method |
| :-: | :---: | :--- | :--- |
| `NFR-01` | Performance | OTP session API `p95 <= 300 ms`, `p99 <= 600 ms`; full OCR+Liveness evaluation `p95 <= 3,500 ms` at `250 TPS` (`2,500 CCU`). | k6 load test against staging with simulated `EXT-01` latency |
| `NFR-02` | Availability | Monthly service uptime `>= 99.95%` (24/7/365). | Synthetic health probe every `15s` + Prometheus burn-rate alert |
| `NFR-03` | Disaster Recovery (`RTO` / `RPO`) | **`RTO <= 15 minutes`** (multi-AZ automated failover); **`RPO = 0 seconds`** for PostgreSQL synchronous primary-standby database and **`RPO <= 5 minutes`** for encrypted object storage cross-region replication. | Quarterly chaos failover drill |
| `NFR-04` | Security & PII | `TLS 1.3` in transit; `AES-256-GCM` envelope encryption for ID images & PII; zero raw National ID or OTP values in application logs. | Automated SAST/DAST + log scrubber check |
