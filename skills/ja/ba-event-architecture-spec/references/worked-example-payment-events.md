# 実例：電子ウォレット決済ドメインイベント（`DE-01`..`DE-02`）

- **`DE-01`（`payment.settled.v1`）：** プロデューサー `payment-service` -> トピック `fin.payments.v1`（パーティションキー `account_id`）-> コンシューマー `ledger-service`・`notification-service`。Outbox 発行・`event_id` 冪等化。
- **`DE-02`（`payment.reversed.v1`）：** 5 回指数バックオフ後に `fin.payments.v1.dlq`（`14 日` 保持）。
- **結果整合性 UX：** 残高画面に「決済確認中」バッジを表示しリードモデル更新（`p95 < 1.5s`）で確定表示。
