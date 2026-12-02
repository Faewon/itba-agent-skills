# リファレンス：イベント駆動アーキテクチャ・AsyncAPI・Outbox パターン

## 1. イベント命名とパーティション順序保証
- すべて**過去形**（`PaymentSettled`、`OrderCancelled`）で命名します。
- 集約ルート ID（`order_id`、`account_id`）を `partition_key` に指定し順序を保証します。

## 2. 信頼性契約
- **トランザクショナル Outbox：** 業務状態と Outbox 行を同一 ACID トランザクションで永続化。
- **コンシューマー冪等性：** `(consumer_group, event_id)` 一意テーブルで重複配信を安全に無視。
- **DLQ・リプレイ：** 指数バックオフ `5` 回失敗後に `<topic>.dlq` へ退避し、修正後リプレイ。
- **結果整合性 UX：** 画面に「処理中・確認待ち」を明示しプッシュまたはポーリングで反映。
