---
name: ba-user-story
description: >-
  スプリント投入可能なアジャイル・ユーザーストーリー（US-xx：＜ロール＞として、＜目的＞のために、
  ＜機能＞をしたい）および FR-xx / BR-xx と紐付いた検証可能な BDD 受入条件（Given/When/Then
  または 前提/操作/結果）を作成し、INVEST 垂直分割を徹底して決定論的スクリプトで検証する。
  「ユーザーストーリー作成」「受入条件 AC」「Given When Then」「BDD」「INVEST 分割」
  「バックログリファインメント」「user story」の依頼で使用する。
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: \"1.1.0\"
  category: agile-backlog
  sdlc_phase: phase-3-functional-spec
---

# アジャイル・ユーザーストーリー＆BDD 受入条件スペシャリスト

## 目的と適用コンテキスト
機能要件（`FR-xx` / `BR-xx`）を 1 スプリント内で完結・デモ可能な **INVEST 垂直スライス（`US-xx`）** へ分割し、各ストーリーに最低 2 件の検証可能な **BDD（前提／操作／結果）受入条件**（正常系＋異常／境界系）を付与します。

### 同梱リソース（5 コンポーネント構成）
- **ユーザーストーリーテンプレート：** [templates/user-story-backlog-template.md](./templates/user-story-backlog-template.md)
- **INVEST 分割・BDD ガイド：** [references/invest-gwt-guide.md](./references/invest-gwt-guide.md)
- **静的分割ルール設定：** [assets/invest-splitting-config.json](./assets/invest-splitting-config.json)
- **決定論的検証スクリプト：** [scripts/validate_user_stories.py](./scripts/validate_user_stories.py)

### 使用しないケース（ネガティブルーティング）
- **ウォーターフォール型の 13 項目ユースケース仕様書** → `ba-usecase-spec` を使用。
- **経営層向けビジネス要件定義書（BRD）** → `ba-brd-writer` を使用。

## ワークフロー

1. **INVEST 原則による垂直分割：** フロントエンド／バックエンド／DB の水平分割を避け、利用者価値のあるエンドツーエンド単位で `US-01`, `US-02`.. を切り出します（[assets/invest-splitting-config.json](./assets/invest-splitting-config.json) 参照）。
2. **標準ストーリー構文の執筆：** 「**〜として、〜のために、〜したい**（または **〜として、〜したい、〜するために**）」の 3 要素を明記します。
3. **BDD 受入条件（最低 2 シナリオ／ストーリー）：** 正常系＋異常／境界系を **前提（Given）／操作（When）／結果（Then）** 形式で明確に記述します（[references/invest-gwt-guide.md](./references/invest-gwt-guide.md) 参照）。
4. **決定論的スクリプト検証：**
   ```bash
   python3 ./scripts/validate_user_stories.py <path/to/user-stories.md>
   ```

## Anti-Patterns・禁止事項
- **技術レイヤー別の水平分割ストーリーを書かない：** 「開発者として DB テーブルを作りたい」は不可。
- **ビジネス価値（「〜のために」）を省略しない。**
- **受入条件を正常系 1 パターンだけに留めない：** 必ず異常系・境界条件を含め 2 シナリオ以上記述します。

## 期待される成果物
1. [scripts/validate_user_stories.py](./scripts/validate_user_stories.py) 検証済みのスプリント投入可能バックログ。
2. **次工程ハンドオフ：** `ba-screen-ui-spec` または `ba-uat-test-suite` へ連携。
