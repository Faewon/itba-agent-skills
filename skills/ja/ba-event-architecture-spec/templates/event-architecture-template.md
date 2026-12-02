# イベント駆動アーキテクチャ・非同期メッセージング仕様書

## 1. ドメインイベントカタログ（`DE-xx`）およびトピック構成
| Event ID | イベント名 | プロデューサー | トピック | パーティションキー | コンシューマー |
| :-: | :--- | :--- | :--- | :-: | :--- |
| `DE-01` | `order.paid.v1` | `payment-service` | `commerce.orders.v1` | `order_id` | `fulfillment-service`, `notification-service` |
| `DE-02` | `order.cancelled.v1` | `order-service` | `commerce.orders.v1` | `order_id` | `inventory-service`, `notification-service` |

## 2. バージョン付きイベントエンベロープ（AsyncAPI / JSON Schema）
- 必須項目：`event_id`（UUID v4）、`event_type`、`schema_version`（`1.0.0`）、`occurred_at`（ISO-8601 UTC）、`correlation_id`、`payload`。

## 3. 配信保証・トランザクショナル Outbox・冪等性
- **発行方式：** プロデューサー ACID トランザクション内の Transactional Outbox（二重書込禁止）。
- **配信保証：** `at-least-once`。各コンシューマーは `(consumer_group, event_id)` 一意テーブルで冪等性を担保。

## 4. リトライ・デッドレターキュー（DLQ）リプレイ手順
- 指数バックオフ `5` 回（`1s, 4s, 16s, 64s, 256s`）後、`commerce.orders.v1.dlq`（保持 `14 日`）へ退避。
- DLQ 滞留 `> 0` が `5 分` 継続したらアラート発報し、原因修正後に冪等リプレイを実行。

## 5. 結果整合性 UX ハンドリング
- 決済送信後は UI に `Pending / 確認中` を表示し、SSE/WebSocket（フォールバック `3s` 間隔ポーリング上限 `30s`）で `DE-01` 反映を待機。
