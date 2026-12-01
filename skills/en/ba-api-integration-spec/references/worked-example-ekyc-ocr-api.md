# Worked Example: `API-02` Submit eKYC Application & OCR Integration Mapping

- **Endpoint:** `POST /api/v1/ekyc/applications`
- **Auth & Headers:** `Authorization: Bearer <JWT>`, `Idempotency-Key: <UUIDv4>` (Required, `24h` TTL), `X-Correlation-ID: <UUIDv4>`
- **SLA & Resilience:** Client p95 `< 3.0s`; Vendor OCR read timeout = `10s` (`0` blind retries on `504`—gracefully degrades to `202 PendingOpsReview`).

---

## 1. Source-to-Target Field Mapping Matrix

| Source JSON Path | Type & Constraints | Req? | Null / Default Rule | Transformation & Business Logic | Target DB `Table.Column` | Log Mask |
| :--- | :--- | :-: | :--- | :--- | :--- | :---: |
| `header.Idempotency-Key` | `string (uuid)` | Yes | Reject `400` if blank | Check Redis/DB `24h` cache before vendor call (`NFR-04`). | `onboarding_application.idempotency_key` | None |
| `$.nationalId` | `string` `^\d{12}$` | Yes | Reject `400` if null | Encrypt `AES-256-GCM`; compute `HMAC-SHA256` duplicate check. | `identity_document.national_id_enc` | `********1234` |
| `$.fullName` | `string (2..150)` | Yes | Reject `400` if null | `TRIM()`, Unicode `NFC`, collapse multiple spaces, uppercase. | `customer.full_name` | Partial |
| `$.dateOfBirth` | `string (date)` | Yes | Reject `400` if null | Parse `YYYY-MM-DD`; verify `age >= 18` on server UTC+7 date (`BR-01`). | `customer.date_of_birth` | `****-**-DD` |
| `$.initialDailyLimit.amount` | `string` decimal | No | Default `"50000000.00"` | Parse `DECIMAL(19,4)`; enforce `<= 100,000,000.00 VND` tier cap. | `payment_account.daily_limit_amount` | None |
| `vendor.ocrConfidence` | `number (0..1)` | — | `null` on `504` timeout | If `>= 0.92` and `liveness >= 0.92` → STP `Active`; else `PendingOpsReview`. | `onboarding_application.ocr_confidence` | None |

---

## 2. HTTP & Domain Error Catalog

| HTTP | `error_code` | Trigger Condition | Retryable? | User-Facing Action |
| :-: | :--- | :--- | :-: | :--- |
| `201` | — | STP Auto-Approved (`ocr >= 0.92` & `liveness >= 0.92`); Core account provisioned | — | Navigate to Active Account screen. |
| `202` | — | Grey-zone score (`0.75..0.91`) or OCR vendor timeout (`> 10s`); queued for 4-eyes Ops review | — | Show *"Under verification (< 15 mins)"* banner. |
| `400` | `ERR_INVALID_NATIONAL_ID` | `nationalId` fails 12-digit regex | No | Highlight National ID input inline. |
| `409` | `ERR_IDEMPOTENCY_CONFLICT` | Same `Idempotency-Key` reused with different payload hash | No | Generate fresh key on genuine user edit. |
| `422` | `ERR_UNDERAGE_BR01` | Applicant age `< 18` years (`BR-01`) | No | Display eligibility notice modal. |
| `422` | `ERR_DUPLICATE_NATIONAL_ID` | Active CIF already exists for `national_id_hash` | No | Redirect to Forgot Password / Login flow. |
