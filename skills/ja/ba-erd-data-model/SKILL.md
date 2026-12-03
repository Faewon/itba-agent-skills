---
name: ba-erd-data-model
description: >-
  PlantUML クロウズフット記法（Crow's Foot）による第3正規形（3NF）論理ERD設計および
  エンタープライズ・データ辞書作成（PK/FK/UK、多対多中間テーブル、DECIMAL(19,4) 固定小数点金額、
  PII暗号化・マスキング、論理削除 Soft Delete vs. 追記専用元帳）を行い、scripts/validate_erd_puml.py
  で検証する。「ERD作成」「データモデル」「データベース設計」「データ辞書」「ER図」「entity relationship」の依頼で使用する。
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: \"1.1.0\"
  category: technical-design
  sdlc_phase: phase-4-technical-design
---

# 論理 ERD（3NF クロウズフット記法）・データ辞書スペシャリスト

## 目的と適用コンテキスト
OOA ドメインモデルと要件を DBA・開発者が即座にレビューできる **3NF 論理 ERD（PlantUML）** と **データ辞書** に落とし込み、浮動小数点金額・物理削除元帳・未解消 M:N 関係などの致命的な設計欠陥を防止します。

### 同梱リソース（5 コンポーネント構成）
- **ERD テンプレート：** [templates/erd-template.puml](./templates/erd-template.puml)
- **データ辞書テンプレート：** [templates/data-dictionary-template.md](./templates/data-dictionary-template.md)
- **3NF・データ辞書規範：** [references/erd-data-dictionary-rules.md](./references/erd-data-dictionary-rules.md)
- **実例（eKYC ERD）：** [references/worked-example-ekyc-erd.md](./references/worked-example-ekyc-erd.md)
- **SQL 型マッピング設定：** [assets/sql-type-mapping.json](./assets/sql-type-mapping.json)
- **決定論的 ERD 検証スクリプト：** [scripts/validate_erd_puml.py](./scripts/validate_erd_puml.py)

### 使用しないケース（ネガティブルーティング）
- **業務概念レベルの GAP 分析・OOA** → `ba-gap-ooa` を使用。
- **既存 DB からの移行マッピング・カットオーバー計画** → `ba-data-migration-cutover` を使用。

## ワークフロー

1. **3NF 論理 ERD の作成（`.puml`）：** [templates/erd-template.puml](./templates/erd-template.puml) に従い全エンティティに `<<PK>>`・`<<FK>>`・`<<UK>>` と多重度を明記し、多対多（M:N）は必ず中間テーブルで解消します。金額・残高カラムは必ず `DECIMAL(19,4)` を使用します。
2. **データ辞書の整備：** [templates/data-dictionary-template.md](./templates/data-dictionary-template.md) および [assets/sql-type-mapping.json](./assets/sql-type-mapping.json) に従い型・制約・PII 暗号化・削除方針（Soft Delete vs. Append-Only）を明記します（[references/erd-data-dictionary-rules.md](./references/erd-data-dictionary-rules.md) および [references/worked-example-ekyc-erd.md](./references/worked-example-ekyc-erd.md) 参照）。
3. **決定論的スクリプト検証：**
   ```bash
   python3 ./scripts/validate_erd_puml.py <path/to/erd.puml>
   ```

## Anti-Patterns・禁止事項
- **金額・残高・手数料カラムに `FLOAT` / `DOUBLE` / `REAL` を使わない：** 必ず `DECIMAL(19,4)` / `NUMERIC` を使用。
- **未解消の多対多（`M:N`）リレーションを ERD に残さない。**
- **取引元帳や監査ログに物理削除（Hard Delete）を適用しない：** 追記専用（Append-Only）とし、訂正は取消仕訳で行う。
- **`<<PK>>` や監査タイムスタンプ（`created_at` / `updated_at`）を省略しない。**

## 期待される成果物
1. [scripts/validate_erd_puml.py](./scripts/validate_erd_puml.py) 検証済みの `.puml` ERD およびデータ辞書 `.md`。
2. **次工程ハンドオフ：** `ba-api-integration-spec` または `ba-data-migration-cutover` へ連携。
