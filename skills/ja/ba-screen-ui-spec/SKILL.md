---
name: ba-screen-ui-spec
description: >-
  開発者が即座に実装可能な画面仕様書（SCR-xx）を作成する。ASCII/Markdown レイアウト図、
  必須5つのUI状態（空状態、ローディング、データあり/成功、エラー、無効/読み取り専用）、
  項目バリデーションマトリクス（必須、桁数・形式・正規表現、PIIマスキング、エラーメッセージ）、
  および二重送信防止（デバウンス）と UC-xx/API-xx 紐付けを備えたボタン・イベント定義表を含む。
  「画面仕様書」「UI仕様」「項目チェック定義」「バリデーションマトリクス」「SCR-xx」「screen spec」の依頼で使用する。
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: \"1.1.0\"
  category: technical-design
  sdlc_phase: phase-4-technical-design
---

# 画面仕様書・項目バリデーションマトリクススペシャリスト（SCR-xx）

## 目的と適用コンテキスト
フロントエンド・バックエンド開発者の解釈ブレをなくすため、各画面（`SCR-xx`）のレイアウト、**必須 5 UI 状態**、項目別入力チェック・マスキング仕様、および **二重送信防止（デバウンス）** 付きイベント定義を網羅した画面仕様書を作成します。

### 同梱リソース（5 コンポーネント構成）
- **画面仕様テンプレート：** [templates/screen-spec-template.md](./templates/screen-spec-template.md)
- **5 UI 状態・項目検証規範：** [references/ui-validation-states-rules.md](./references/ui-validation-states-rules.md)
- **実例（eKYC 確認画面）：** [references/worked-example-ekyc-screen.md](./references/worked-example-ekyc-screen.md)
- **項目検証プリセット設定：** [assets/field-validation-presets.json](./assets/field-validation-presets.json)
- **決定論的検証スクリプト：** [scripts/validate_screen_spec.py](./scripts/validate_screen_spec.py)

### 使用しないケース（ネガティブルーティング）
- **ブラウザで 5 状態を切替実演できる HTML ワイヤーフレーム生成** → `ba-wireframe-prototype` を使用。
- **サーバー側 OpenAPI 契約書作成** → `ba-api-integration-spec` を使用。

## ワークフロー

1. **画面メタデータと ASCII レイアウト定義：** `SCR-xx` を採番し `FR-xx` / `UC-xx` / `API-xx` へ紐付けます。
2. **必須 5 UI 状態の完全定義：** ① 空状態（Empty）、② ローディング（Loading / Skeleton）、③ データあり／成功（Populated / Success）、④ エラー（Error）、⑤ 無効／読み取り専用（Disabled / Read-Only）を全項目記述します。
3. **項目バリデーションマトリクス作成：** [assets/field-validation-presets.json](./assets/field-validation-presets.json) と [references/ui-validation-states-rules.md](./references/ui-validation-states-rules.md) に従い、必須・桁数／形式・マスキング・エラーメッセージを明示します。
4. **ボタン・イベント定義表の作成：** `BTN-xx` ごとに二重送信防止（`500ms` デバウンス＋処理中ボタン無効化 Spinner）と `UC-xx`/`API-xx` バインディングを定義します（[references/worked-example-ekyc-screen.md](./references/worked-example-ekyc-screen.md) 参照）。
5. **決定論的スクリプト検証：**
   ```bash
   python3 ./scripts/validate_screen_spec.py <path/to/screen-spec.md>
   ```

## Anti-Patterns・禁止事項
- **「データあり正常状態」だけ書いて空状態・ローディング・エラー・読み取り専用状態を省かない。**
- **送信ボタンの二重クリック防止（デバウンス＋スピナー）を省略しない。**
- **読み取り専用画面で本人確認番号や口座番号などの PII をマスクせず平文表示しない。**

## 期待される成果物
1. [scripts/validate_screen_spec.py](./scripts/validate_screen_spec.py) 検証済みの画面仕様書。
2. **次工程ハンドオフ：** `ba-wireframe-prototype` で対話型モックを生成、または `ba-api-integration-spec` へ連携。
