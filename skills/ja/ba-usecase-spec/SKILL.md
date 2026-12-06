---
name: ba-usecase-spec
description: >-
  「ユースケース図」「ユースケース仕様書」「UC仕様」「include と
  extend」「基本フロー・例外フロー」「use case
  spec」の依頼で使用する。PlantUML による UML ユースケース図（<<include
  >>、<<extend>>、汎化を厳密に区別）および標準13項目のユースケース仕様書（UC-xx
  ：トリガー vs. 事前条件、代替フロー 4a vs. 例外フロー E1
  を明確分離）を作成し、決定論的スクリプトで検証する。
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: "1.1.0"
  category: functional-spec
  sdlc_phase: phase-3-functional-spec
---

# UML ユースケース図・13 項目仕様書スペシャリスト

## 目的と適用コンテキスト
機能要件（`FR-xx`）をアクターとシステムの具体的な対話手順へ落とし込み、**PlantUML ユースケース図** および **標準 13 項目ユースケース仕様書（`UC-xx`）** を策定します。

### 同梱リソース（5 コンポーネント構成）
- **ユースケース図テンプレート：** [templates/usecase-diagram-template.puml](./templates/usecase-diagram-template.puml)
- **ユースケース仕様テンプレート：** [templates/usecase-spec-template.md](./templates/usecase-spec-template.md)
- **UML ユースケース作成規範：** [references/usecase-rules-template.md](./references/usecase-rules-template.md)
- **13 項目スキーマ定義：** [assets/usecase-13-fields-schema.json](./assets/usecase-13-fields-schema.json)
- **決定論的検証スクリプト：** [scripts/validate_usecase_spec.py](./scripts/validate_usecase_spec.py)

### 使用しないケース（ネガティブルーティング）
- **アジャイル・ユーザーストーリー（〜として、〜したい）の作成** → `ba-user-story` を使用。
- **単一オブジェクトの状態遷移図** → `ba-uml-state-activity` を使用。

## ワークフロー

1. **PlantUML ユースケース図の作成：**
   - [templates/usecase-diagram-template.puml](./templates/usecase-diagram-template.puml) に基づきシステム境界とアクターを定義します。
   - `<<include>>` は常に必須呼出される共通サブ機能のみに使用し、**絶対に「ログイン（Login）」へ `<<include>>` しない**（認証済み状態は事前条件に記載）。
   - 条件付き拡張は拡張側から基本側へ `<<extend>>` を向けます。

2. **13 項目ユースケース仕様書の作成（`UC-01..`）：**
   - [references/usecase-rules-template.md](./references/usecase-rules-template.md) に従い、アクター、トリガー、事前条件、事後条件、基本フロー、代替フロー（`3a`）、例外フロー（`E1`）を漏れなく記述します。

3. **決定論的スクリプト検証：**
   ```bash
   python3 ./scripts/validate_usecase_spec.py <path/to/usecase-spec.md> <path/to/usecase.puml>
   ```

## Anti-Patterns・禁止事項
- **業務ユースケースから「ログイン」へ `<<include>>` を引かない：** ログインはセッションの事前条件（Pre-Condition）です。
- **トリガー（起動アクション）と事前条件（開始前の前提状態）を混同しない。**
- **例外フロー（タイムアウト・業務ルール違反・権限エラー）を省略しない。**

## 期待される成果物
1. [scripts/validate_usecase_spec.py](./scripts/validate_usecase_spec.py) 検証済みの `.puml` ユースケース図および 13 項目 `.md` 仕様書。
2. **次工程ハンドオフ：** `ba-uml-state-activity`、`ba-screen-ui-spec`、または `ba-api-integration-spec` へ連携。
