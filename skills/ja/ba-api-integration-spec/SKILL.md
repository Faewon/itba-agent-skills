---
name: ba-api-integration-spec
description: >-
  「API仕様書」「インターフェース設計」「項目マッピング」「シーケンス図」「OpenAPI契約」
  「Webhook仕様」の依頼で使用する。エンタープライズ REST & Webhook API
  連携仕様書（API-xx）、OpenAPI 3.1 契約、項目マッピング表（Null/初期値・変
  換ロジック）、HTTP＋業務エラーコード一覧、耐障害設計（Idempotency-Key、タイム
  アウト、指数バックオフ、HMAC Webhook
  署名検証）、およびscripts/validate_sequence_puml.py
  で検証される PlantUML シーケンス図を作成する。
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: "1.1.0"
  category: technical-design
  sdlc_phase: phase-4-technical-design
---

# REST / Webhook API 連携仕様・シーケンス図スペシャリスト

## 目的と適用コンテキスト
外部パートナーやマイクロサービス間で即座に結合テストできる **API 契約パック**（仕様書 `API-xx`・OpenAPI 3.1 YAML・項目マッピング・エラーカタログ・耐障害設計・PlantUML シーケンス図）を作成します。

### 同梱リソース（5 コンポーネント構成）
- **API 仕様テンプレート：** [templates/api-spec-template.md](./templates/api-spec-template.md)
- **OpenAPI 3.1 テンプレート：** [templates/openapi-template.yaml](./templates/openapi-template.yaml)
- **シーケンス図テンプレート：** [templates/sequence-template.puml](./templates/sequence-template.puml)
- **マッピング・耐障害規範：** [references/api-mapping-resilience-rules.md](./references/api-mapping-resilience-rules.md)
- **実例（eKYC OCR API）：** [references/worked-example-ekyc-ocr-api.md](./references/worked-example-ekyc-ocr-api.md)
- **標準 HTTP エラーカタログ：** [assets/http-error-catalog.json](./assets/http-error-catalog.json)
- **決定論的シーケンス図検証スクリプト：** [scripts/validate_sequence_puml.py](./scripts/validate_sequence_puml.py)

### 使用しないケース（ネガティブルーティング）
- **BPMN 2.0 業務フロー図** → `ba-bpmn-architect` を使用。
- **データベース ERD 設計** → `ba-erd-data-model` を使用。

## ワークフロー

1. **API 契約と項目マッピング表の作成（`API-01..`）：** [templates/api-spec-template.md](./templates/api-spec-template.md) と [templates/openapi-template.yaml](./templates/openapi-template.yaml) に従い、認証・`Idempotency-Key`・項目変換規則を明記します。
2. **エラーカタログと分散耐障害ルールの定義：** [assets/http-error-catalog.json](./assets/http-error-catalog.json) および [references/api-mapping-resilience-rules.md](./references/api-mapping-resilience-rules.md) に従い、外部タイムアウト時は即時失敗扱いせず `PENDING_RECONCILIATION` として照合キューへ保存し、Webhook は HMAC-SHA256 署名検証を必須とします（[references/worked-example-ekyc-ocr-api.md](./references/worked-example-ekyc-ocr-api.md) 参照）。
3. **PlantUML シーケンス図の作成と検証：** [templates/sequence-template.puml](./templates/sequence-template.puml) 準拠で全参加者事前宣言、`activate/deactivate` および `alt/opt/end` の完全整合を保ち検証します：
   ```bash
   python3 ./scripts/validate_sequence_puml.py <path/to/sequence.puml>
   ```

## Anti-Patterns・禁止事項
- **更新系 API から `Idempotency-Key` を省略しない。**
- **外部 API タイムアウトを確定失敗（FAILED）と誤認して即座に返金・二重実行しない：** 必ず `PENDING_RECONCILIATION` で保留し非同期照合する。
- **Webhook で HMAC 署名・タイムスタンプ検証を省略しない。**
- **シーケンス図の `deactivate` や `end` の閉じ忘れを残さない。**

## 期待される成果物
1. API 連携仕様書 `.md`、OpenAPI `.yaml`、および [scripts/validate_sequence_puml.py](./scripts/validate_sequence_puml.py) 検証済みの `.puml` シーケンス図。
2. **次工程ハンドオフ：** `ba-sql-analytics-report` または `ba-uat-test-suite` へ連携。
