# Software Requirements Specification (SRS) — Digital Bank eKYC Onboarding

- **Version:** `v1.0 (Sign-Off)`
- **Standard:** ISO/IEC/IEEE 29148 Enterprise Edition
- **Upstream BRD:** `brd.md` (`OBJ-01`, `BR-01..03`, `FR-01..03`)

## 1. System Context & External Interfaces
- **Channels:** Mobile Banking App (iOS/Android) and Internal Ops Web Portal.
- **External Integrations:**
  - `EXT-01` SMS OTP Gateway (REST HTTPS, timeout `5s`).
  - `EXT-02` National Chip ID OCR & Liveness Engine (REST HTTPS, timeout `10s`).
  - `EXT-03` Core Banking CIF & Account Provisioning API (internal mTLS, `Idempotency-Key`).

## 2. System Functional Modules
| SYS ID | Module Name | Linked FR / BR | Linked UC / Screen / API | Core System Behavior |
| :-: | :--- | :---: | :---: | :--- |
| `SYS-01` | Phone OTP Verification Service | `FR-01`, `BR-02` | `UC-01`, `SCR-01`, `API-01` | Generates CSPRNG 6-digit OTP (`120s` TTL, Redis counter); locks phone for `15 min` on 3rd consecutive failure. |
| `SYS-02` | eKYC Submission & STP Scoring Engine | `FR-02`, `BR-01` | `UC-02`, `SCR-02`, `API-02` | Enforces `Idempotency-Key` (`24h` TTL), validates age `>= 18` (`BR-01`), routes OCR/Liveness `>= 0.92` to STP `AutoApproved`, `0.75..0.91` or vendor timeout to `PendingOpsReview`. |
| `SYS-03` | Ops Maker–Checker Workbench | `FR-03`, `BR-03` | `UC-03`, `SCR-03`, `API-03` | Enforces server-side SoD (`approver_id != verifier_id`), records standardized rejection code, appends WORM `AuditLog`. |

## 3. Scheduled Batch & Cron Jobs
| Cron ID | Schedule (UTC+7) | Lock & Idempotency | Behavior & Failure Alerting |
| :-: | :---: | :--- | :--- |
| `CRON-01` | Every `15 min` (`*/15 * * * *`) | Distributed Redis lock `lock:ekyc:expiry` (`10m` TTL) | Transitions `Draft` / `PendingEKYC` applications idle `> 24h` to `Expired`; idempotent conditional `UPDATE WHERE status IN ('Draft','PendingEKYC')`. Alerts `#ekyc-ops` on `>= 2` consecutive failures. |
| `CRON-02` | Daily `00:15` (`15 0 * * *`, `T+1` cut-off `23:59:59`) | DB advisory lock + batch date key | Reconciles `Approved` applications against Core Banking `payment_account` count (`0` variance required); raises P1 PagerDuty alert on mismatch. |

## 4. Technical Non-Functional & Recovery Targets
- **Latency & Throughput (`NFR-01`, `NFR-02`):** Read APIs p95 `< 1.0s`; OCR/Liveness p95 `< 3.0s` at `1,000 CCU`.
- **Security & Encryption (`NFR-06`):** TLS 1.3 in transit; AES-256-GCM column encryption for `national_id` and `phone_number`.
- **Disaster Recovery:** `RPO <= 15 minutes` (continuous WAL archiving), `RTO <= 2 hours`.
