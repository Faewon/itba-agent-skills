---
name: ba-event-architecture-spec
description: >-
  イベント駆動アーキテクチャ（EDA）、Kafka/RabbitMQ/PubSub
  非同期メッセージング、AsyncAPI、Outbox/DLQ
  仕様を作成する際に使用してください。イベント駆動アーキテクチャ（EDA）および
  Kafka/RabbitMQ/PubSub 非同期メッセージング仕様を作成します。ドメインイベン
  トカタログ（DE-xx）、プロデューサー／コンシューマートピック・パーティションキー対応表、バー
  ジョン付き AsyncAPI/JSON Schema エンベロープ（event_id、occur
  red_at、schema_version）、トランザクショナル Outbox
  と冪等性、デッドレターキュー（DLQ）再試行・リプレイ手順、結果整合性 UX
  を定義します。同期REST
  API（ba-api-integration-spec）には使用しないでください。
license: MIT
compatibility: Designed for AI coding agents supporting the agentskills.io 5-component specification
metadata:
  author: itba-agent-skills
  version: "1.1.0"
  language: ja
  category: business-analysis
---

# イベント駆動アーキテクチャ・非同期メッセージング仕様（`DE-xx`）

## このスキルを使用しないケース
- 同期リクエスト・レスポンス REST/Webhook 契約 -> `ba-api-integration-spec` を使用。
- リレーショナル DB ERD -> `ba-erd-data-model` を使用。
- 単一エンティティ状態遷移図 -> `ba-uml-state-activity` を使用。

## 入力ディスカバリーゲート
(1) ブローカー（Kafka、RabbitMQ、Pub/Sub）、(2) 順序保証とパーティションキー、(3) 配信保証（`at-least-once`＋コンシューマー冪等性）、(4) DLQ 保持・リプレイ SLA を確認します。未確定は `[要確認]`。

## 実行ワークフロー
1. **ドメインイベントカタログ（`DE-xx`）：** 過去形命名（`OrderPaid`）で [references/event-driven-asyncapi-guide.md](./references/event-driven-asyncapi-guide.md) および [assets/event-delivery-guarantees.json](./assets/event-delivery-guarantees.json) に従いマッピングします。
2. **エンベロープスキーマと Outbox 冪等性：** [templates/event-architecture-template.md](./templates/event-architecture-template.md) に `event_id`、`occurred_at`、`schema_version`、Outbox、重複排除を定義します。
3. **リトライ・DLQ リプレイ・結果整合性 UX：** [references/worked-example-payment-events.md](./references/worked-example-payment-events.md) を参照して規定します。
4. **決定論的検証ゲート：**
   ```bash
   python3 ./scripts/validate_event_spec.py <path/to/event-spec.md>
   ```

## Anti-Patterns・禁止事項
- **DB 更新とブローカー発行の二重書き込み（Dual-Write）をしない：** 必ずトランザクショナル Outbox または CDC を採用します。
- **コンシューマー冪等性（`event_id` 重複排除）を省略しない。**
- **パーティションキーを未定義にしない。**
- **DLQ を監視・リプレイ手順なしで放置しない。**

## 期待される成果物
1. [scripts/validate_event_spec.py](./scripts/validate_event_spec.py) 検証済みのイベント駆動アーキテクチャ仕様書（`DE-xx`）。
