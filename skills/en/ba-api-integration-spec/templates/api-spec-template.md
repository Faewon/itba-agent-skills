# API INTEGRATION SPECIFICATION (`API-xx`)

- **API ID & Name:** `API-01 — <Endpoint Name>`
- **Method & Path:** `POST /api/v1/<resource>`
- **Direction:** `<Frontend -> Backend / Backend -> External Partner / Inbound Webhook>`
- **Auth & Security:** `Bearer JWT (OAuth2)` · TLS 1.3 · PII Log Scrubbing
- **Resilience & SLA:** Timeout = `<5s / 10s>` · `Idempotency-Key` (`24h` TTL) · Rate Limit = `<60 req/min>` (`[TO BE CONFIRMED]`)

---

## 1. Request & Response Field Mapping Matrix (Source-to-Target)

| Direction | JSON Path | Type & Format | Req? | Null / Default Rule | Validation & Transformation Logic | Target `Table.Column` | Log Masking |
| :---: | :--- | :--- | :-: | :--- | :--- | :--- | :---: |
| Req Header | `Idempotency-Key` | `UUIDv4` | Yes | Reject `400` if missing | Deduplicate within `24h` TTL (`NFR-04`). | `transactions.idempotency_key` | None |
| Req Body | `$.amount` | `string` decimal | Yes | Reject `400` if null | Cast `DECIMAL(19,4)`; check `> 0.00` (`BR-01`). | `transactions.amount` | None |
| Req Body | `$.currency` | `string (ISO-4217)` | Yes | Default `"VND"` | Must match account currency. | `transactions.currency_code` | None |
| Req Body | `$.customerPhone` | `string (E.164)` | Yes | Reject `400` if null | Encrypt `AES-256-GCM` before DB persistence. | `customers.phone_enc` | `******7890` |
| Resp Body | `$.data.transactionId` | `UUID` | Yes | Never null on `201` | Generated surrogate PK. | `transactions.txn_id` | None |
| Resp Body | `$.data.status` | `string (enum)` | Yes | — | `'COMPLETED' \| 'PENDING_REVIEW' \| 'FAILED'` | `transactions.status` | None |

---

## 2. HTTP & Domain Error Catalog

| HTTP Status | `error_code` | Business / Technical Trigger | Retryable? | Client / Upstream Handling |
| :-: | :--- | :--- | :-: | :--- |
| `400` | `ERR_SCHEMA_INVALID` | Missing mandatory field or invalid format | No | Fix request payload / show inline field error. |
| `401` | `ERR_UNAUTHORIZED` | Expired or invalid bearer token | Refresh token | Refresh access token once, then re-login. |
| `403` | `ERR_FORBIDDEN_RBAC` | Insufficient role permission or SoD violation | No | Display permission denied state. |
| `409` | `ERR_IDEMPOTENCY_CONFLICT` | Same `Idempotency-Key` sent with altered body | No | Mint new `Idempotency-Key` for new intent. |
| `422` | `ERR_BUSINESS_RULE` | Domain rule violation (`BR-xx`) | No | Display mapped localized message. |
| `429` | `ERR_RATE_LIMITED` | Burst rate exceeded | Yes (`Retry-After`) | Back off per `Retry-After` seconds. |
| `504` | `ERR_PARTNER_TIMEOUT` | External partner exceeded timeout (`[TO BE CONFIRMED]`) | Yes (same key) | Route to `PENDING` reconciliation or retry safely. |

---

## 3. Companion Artifacts
- **OpenAPI 3.1 Contract:** `openapi-template.yaml`
- **Sequence Diagram:** `sequence-template.puml` (verified via `./scripts/validate_sequence_puml.py`)
