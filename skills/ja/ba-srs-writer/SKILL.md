---
name: ba-srs-writer
description: >-
  ISO/IEC/IEEE 29148 準拠のシステム要件仕様書（SRS）または基本機能仕様書（FSD）を作成し、
  ビジネス要件（FR-xx、BR-xx）を決定論的なシステム要件（SYS-xx）、システムコンテキストと
  外部インターフェース、計算・丸め処理ロジック、デシジョンテーブル、バッチ・定期ジョブ仕様
  （CRON-xx）、同時実行制御、定量化された RTO/RPO 非機能要件へ展開する。「SRS作成」
  「FSD作成」「システム要件仕様書」「バッチジョブ仕様」「write SRS」の依頼で使用する。
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: \"1.1.0\"
  category: technical-design
  sdlc_phase: phase-3-functional-spec
---

# ISO/IEC/IEEE 29148 システム要件仕様書（SRS / FSD）スペシャリスト

## 目的と適用コンテキスト
BRD のビジネス要件（`FR-xx` / `BR-xx`）をエンジニアが実装・テスト可能な **システム要件（`SYS-xx`）** へ厳密に落とし込み、外部インターフェース境界、計算丸め規則、定期バッチ（`CRON-xx`）、同時実行ロックおよび `RTO/RPO` 災害復旧目標を確定します。

### 同梱リソース（5 コンポーネント構成）
- **SRS テンプレート：** [templates/srs-template.md](./templates/srs-template.md)
- **ISO 29148・バッチ規範：** [references/ieee29148-srs-rules.md](./references/ieee29148-srs-rules.md)
- **実例（eKYC SRS）：** [references/worked-example-ekyc-srs.md](./references/worked-example-ekyc-srs.md)
- **静的検証設定：** [assets/srs-cron-rto-config.json](./assets/srs-cron-rto-config.json)
- **決定論的検証スクリプト：** [scripts/validate_srs_doc.py](./scripts/validate_srs_doc.py)

### 使用しないケース（ネガティブルーティング）
- **経営承認用のビジネス要件定義書（BRD）** → `ba-brd-writer` を使用。
- **テーブル・カラム詳細の ERD 設計** → `ba-erd-data-model` を使用。

## ワークフロー

1. **システムコンテキスト・外部インターフェースの定義：** 外部接続先のプロトコル、タイムアウト、フォールバックを明記します。
2. **全 `FR-xx` の `SYS-xx` への展開：** 各 `SYS-xx` が最低 1 件の `FR-xx` を追跡するよう紐付け、丸め規則（`HALF_UP` / `DECIMAL`）や楽観ロックを明記します。
3. **バッチ・定期ジョブ（`CRON-xx`）の定義：** スケジュール式／タイムゾーンに加え、分散ロック・冪等再実行・指数バックオフリトライ・DLQ・アラートの耐障害要件を必須記載します。
4. **定量 NFR および `RTO / RPO` の明記：** [references/ieee29148-srs-rules.md](./references/ieee29148-srs-rules.md) および [references/worked-example-ekyc-srs.md](./references/worked-example-ekyc-srs.md) を参照。
5. **決定論的スクリプト検証：**
   ```bash
   python3 ./scripts/validate_srs_doc.py <path/to/srs.md>
   ```

## Anti-Patterns・禁止事項
- **上流 `FR-xx` と紐付かない孤立 `SYS-xx` を作成しない。**
- **スケジュールのみ記載してリトライ・冪等・DLQ・アラートを省いた `CRON-xx` を書かない。**
- **`RTO` / `RPO` 数値基準を省略しない。**
- **未解決の `[要確認]` を残したまま最終ベースライン承認へ出さない。**

## 期待される成果物
1. [scripts/validate_srs_doc.py](./scripts/validate_srs_doc.py) 検証済みの SRS / FSD 仕様書。
2. **次工程ハンドオフ：** `ba-usecase-spec`、`ba-screen-ui-spec`、`ba-erd-data-model`、`ba-api-integration-spec` へ連携。
