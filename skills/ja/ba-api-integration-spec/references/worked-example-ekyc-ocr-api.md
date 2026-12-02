# 実例：`API-01` — モバイル eKYC 送信・外部 OCR 連携契約

- `POST /api/v1/ekyc/applications`（Bearer JWT ＋ `Idempotency-Key`）。
- 外部 OCR タイムアウト `3s`、指数バックオフ 2 回リトライ後もタイムアウト時は `202 Accepted (PENDING_RECONCILIATION)` を返却。
