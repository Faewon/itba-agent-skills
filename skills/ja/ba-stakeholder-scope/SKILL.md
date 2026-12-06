---
name: ba-stakeholder-scope
description: >-
  「ステークホルダー分析」「ステークホルダー登録簿」「影響度関心度マトリクス」「スコープ定義」「対
  象範囲・対象外」「stakeholder
  register」の依頼で使用する。影響度-関心度マトリクス（Power-Interest
  Matrix 4象限）を用いてプロジェクトのステークホルダーを分析し、標準10列のITBAステー
  クホルダー登録簿（Stakeholder
  Register）を作成するとともに、顧客アプリと運用管理画面（Ops Portal）を分離した
  スコープ内（In-Scope）／スコープ外（Out-of-Scope）境界を定義する。
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: "1.1.0"
  category: discovery-elicitation
  sdlc_phase: phase-1-initiation
---

# ステークホルダー分析・スコープ境界定義スペシャリスト

## 目的と適用コンテキスト
プロジェクト立ち上げフェーズ（Phase 1）において、関係者の利害と承認権限を **標準 10 列 ITBA ステークホルダー登録簿** に整理し、さらに顧客向けセルフサービス画面（Customer App / Web）とバックオフィス運用管理画面（Ops Portal）を明確に切り分けた **スコープ内／スコープ外境界表** を策定してスコープクリープを防止します。

### 同梱リソース（5 コンポーネント構成）
- **出力テンプレート：** [templates/stakeholder-scope-template.md](./templates/stakeholder-scope-template.md)
- **10 列作成ルール・4 象限戦略：** [references/stakeholder-10-cols.md](./references/stakeholder-10-cols.md)
- **実例（デジタル銀行 eKYC）：** [references/worked-example-ekyc.md](./references/worked-example-ekyc.md)
- **静的ルール設定：** [assets/stakeholder-register-config.json](./assets/stakeholder-register-config.json)
- **決定論的検証スクリプト：** [scripts/validate_stakeholder_register.py](./scripts/validate_stakeholder_register.py)

### 使用しないケース（ネガティブルーティング）
- **ヒアリング質問票やインタビュー計画の作成** → `ba-elicitation-plan` を使用。
- **会議議事録と確認メールの作成** → `ba-meeting-minutes` を使用。
- **完全な `OBJ/BR/FR/NFR` 要件定義書（BRD）の執筆** → `ba-brd-writer` を使用。

## ワークフロー

1. **入力チェック（ディスカバリーゲート）：**
   - 企画背景、主要関係者、フェーズ分けを確認し、未確定の氏名や承認権は `[要確認]` と明記します。

2. **標準 10 列ステークホルダー登録簿の作成：**
   - [references/stakeholder-10-cols.md](./references/stakeholder-10-cols.md) に従い、番号・ステークホルダー／役割・区分・主な関心事・影響度・関心度・管理象限・コミュニケーション戦略・**戦略担当（開発・デリバリー側ロール `PM / BA / Tech Lead / SA` 限定）**・リスク／備考の 10 列を構成します。
   - [references/worked-example-ekyc.md](./references/worked-example-ekyc.md) および [references/babok-11-roles-raci-personas.md](./references/babok-11-roles-raci-personas.md) を参照し、BABOK v3 の 11 種の標準役割（スポンサー、規制当局、運用審査チーム、基幹 IT、サプライヤー等）の抜け漏れを防ぎます。

3. **チャネル分離型のスコープ内／スコープ外定義：**
   - **スコープ内（In-Scope — Phase 1 MVP）：** 顧客アプリ（Customer App）と運用管理画面（Ops Portal）を別セクションに分離。
   - **スコープ外（Out-of-Scope — Phase 2 以降／除外）：** 今期対象外とする項目と理由を明記。

4. **決定論的スクリプト検証：**
   ```bash
   python3 ./scripts/validate_stakeholder_register.py <path/to/stakeholder-scope.md>
   ```
   10 列構造、戦略担当のロール適合、スコープ内外の両方存在が終了コード `0` で合格することを確認します。

## Anti-Patterns・禁止事項
- **「戦略担当」列に顧客・スポンサー・経営層・ベンダーを記入しない：** 戦略担当はアプローチを実行する **プロジェクト推進側（PM、BA、テックリード、SA）** に限定します。
- **運用バックオフィスやコンプライアンス部門を登録簿から漏らさない。**
- **スコープ外（対象外）リストを省略しない。**
- **顧客アプリ機能と運用管理画面（審査・RBAC・監査ログ）を混在させない。**

## 期待される成果物
1. [scripts/validate_stakeholder_register.py](./scripts/validate_stakeholder_register.py) 検証済みのステークホルダー登録簿およびスコープ境界定義書。
2. **次工程ハンドオフ：** `ba-elicitation-plan` または `ba-brd-writer` へ連携。
