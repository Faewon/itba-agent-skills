# Enterprise API Mapping, Error Handling & Integration Resilience Rules

## 1. Idempotency, Timeout & Retry Matrix

| Scenario | Required Mechanism | BA Specification Standard |
| :--- | :--- | :--- |
| **Client retries `POST` after network drop** | `Idempotency-Key` request header (`UUID`, `24h` TTL) | Same key + identical payload hash → return cached status/body; same key + mutated payload → `409 ERR_IDEMPOTENCY_CONFLICT`. |
| **External vendor slow / unresponsive** | Hard Client Timeout + Circuit Breaker | Set explicit connect (`2s`) + read timeout (`5–10s`); open circuit breaker if `5xx`/timeout rate `> 50%` over `20` requests (`30s` cool-down). |
| **Transient `502 / 503 / 504 / 429`** | Bounded Exponential Backoff + Jitter | Max `3` retries (`1s`, `2s`, `4s` + jitter) **only** when request carries `Idempotency-Key` or uses safe `GET`. Never auto-retry `400 / 401 / 403 / 422`. |
| **Inbound Partner Webhook** | HMAC-SHA256 + Replay Guard + Dedupe | Verify `X-Signature-256` over raw body + `X-Timestamp` (`<= 300s` skew); deduplicate `event_id` in DB (`UNIQUE`), ACK `200/202` within `2s` before async processing. |

---

## 2. Standard HTTP & Domain Error Code Taxonomy

Separate **transport/syntax errors** from **business rule rejections (`BR-xx`)**:

| HTTP Status | Canonical Use | Retryable? | Example Domain Code |
| :---: | :--- | :---: | :--- |
| `400 Bad Request` | Malformed JSON, missing required field, regex/type mismatch | No | `ERR_VALIDATION_SCHEMA` |
| `401 Unauthorized` | Missing or expired JWT / OAuth2 bearer token | After token refresh | `ERR_AUTH_TOKEN_EXPIRED` |
| `403 Forbidden` | Valid token lacks RBAC permission or violates Maker–Checker SoD | No | `ERR_SOD_SELF_APPROVAL` |
| `404 Not Found` | Target resource ID does not exist (or hidden by tenant isolation) | No | `ERR_APPLICATION_NOT_FOUND` |
| `409 Conflict` | Duplicate unique resource or `Idempotency-Key` payload mismatch | No | `ERR_IDEMPOTENCY_CONFLICT` |
| `422 Unprocessable Entity` | Valid syntax, but violates business rule (`BR-xx`, e.g., age `< 18`, insufficient balance) | No | `ERR_UNDERAGE_BR01` |
| `429 Too Many Requests` | Exceeded rate limit or OTP lockout threshold (`Retry-After` header) | After `Retry-After` | `ERR_RATE_LIMIT_EXCEEDED` |
| `502 / 504 Gateway` | Upstream Core / OCR vendor error or timeout (`fallback` triggered if applicable) | Yes (with Idempotency) | `ERR_UPSTREAM_TIMEOUT` |

---

## 3. Source-to-Target Field Mapping Checklist

1. **Null vs. Missing vs. Empty String (`""`):** Explicitly state whether `""` is trimmed to `null`, rejected (`400`), or stored as empty.
2. **Date, Time & Timezone:** Enforce `ISO-8601` (`YYYY-MM-DD` for calendar dates like `date_of_birth`; `2026-06-01T08:30:00Z` UTC for timestamps).
3. **Money Serialization:** Represent money as `{ "amount": "250000.00", "currency": "VND" }` (`string` matching `^\d+(\.\d{1,4})?$`) to eliminate JavaScript/JSON float drift.
4. **Log Masking Column:** Mark every PII/secret field (`Mask: Last 4` / `Redact`) so developers configure gateway log scrubbers at build time.
