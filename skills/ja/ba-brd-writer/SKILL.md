---
name: ba-brd-writer
description: >-
  「BRD作成」「ビジネス要件定義書」「機能一覧」「MoSCoW優先度」「write BRD」の依
  頼で使用する。ビジネス目標（OBJ-xx）、業務ルール（BR-xx）、チャネル分離型MoSCoW
  機能要件（FR-xx：Must上限<=70%、顧客アプリ vs. 運用管理画面）、定量化された非
  機能要件（NFR-xx）、およびセキュリティ・データ整合性ガードレールを貫通させたトレーサブルな
  ビジネス要件定義書（BRD）を作成する。
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: "1.1.0"
  category: business-analysis
  sdlc_phase: phase-2-analysis
---

# ビジネス要件定義書（BRD）執筆スペシャリスト

## 目的と適用コンテキスト
ヒアリング結果やステークホルダー定義書から、`OBJ-xx` → `BR-xx` → `FR-xx` → `NFR-xx` が一貫して追跡可能な **エンタープライズ品質のビジネス要件定義書（BRD）** を作成します。

### 同梱リソース（5 コンポーネント構成）
- **BRD テンプレート：** [templates/brd-template.md](./templates/brd-template.md)
- **NFR 定量化・MoSCoW 規範：** [references/brd-nfr-moscow.md](./references/brd-nfr-moscow.md)
- **ドメイン別セキュリティ・法令ガードレール：** [references/domain-guardrails.md](./references/domain-guardrails.md)
- **静的検証設定：** [assets/brd-moscow-nfr-config.json](./assets/brd-moscow-nfr-config.json)
- **決定論的検証スクリプト：** [scripts/validate_brd.py](./scripts/validate_brd.py)

### 使用しないケース（ネガティブルーティング）
- **画面項目バリデーション表や API 契約・システム仕様（SRS）の作成** → `ba-srs-writer` / `ba-screen-ui-spec` を使用。
- **アジャイル・ユーザーストーリー（Given/When/Then）の作成** → `ba-user-story` を使用。
- **未確定の会議メモ整理** → 先に `ba-meeting-minutes` で `DEC-xx` を確定。

## ワークフロー

1. **入力チェック：** `OBJ-xx`、主要ステークホルダー、スコープ内外を確認し、不足情報は `[要確認]` と明示します（KPI や SLA の捏造禁止）。
2. **7 大セクションの執筆：** [templates/brd-template.md](./templates/brd-template.md) に準拠し、エグゼクティブサマリー・`OBJ-xx` → チャネル分離スコープ → ステークホルダー → `BR-xx` → `FR-xx`（MoSCoW `Must <= 70%`）→ 定量 `NFR-xx` → セキュリティ差し戻し・確認事項を構成します。
3. **ドメインガードレール監査：** [references/domain-guardrails.md](./references/domain-guardrails.md) に照らし、外部チャット経由での本人確認書類代理受領や平文 PII、冪等キー欠如といった危険要求は `FR-xx` へ入れず、**セキュリティ差し戻し記録と代替案** として記載します。
4. **決定論的スクリプト検証：**
   ```bash
   python3 ./scripts/validate_brd.py <path/to/brd.md>
   ```

## Anti-Patterns・禁止事項
- **曖昧な NFR を書かない：** 「高速」「使いやすい」「高セキュリティ」は却下。必ず `p95 < 1.0s`、`1,000 CCU`、稼働率 `>= 99.9%`、`RPO <= 15 min`、`RTO <= 2h`、`TLS 1.3`、`AES-256`、`Idempotency Key` 等で定量化します。
- **`FR-xx` の 70% 超を `Must` にしない：** MVP 肥大化を防ぐため `Should / Could / Won't` へ適正配分します。
- **顧客アプリ機能と運用管理画面（Ops Portal）を混在させない。**
- **トレーサビリティ ID（`OBJ/BR/FR/NFR`）を省略しない。**

## 期待される成果物
1. [scripts/validate_brd.py](./scripts/validate_brd.py) 検証済みの完全な BRD 文書（BABOK 4 層要求分類・8 優先基準は [references/babok-req-schema-prioritization.md](./references/babok-req-schema-prioritization.md) 参照）。
2. **次工程ハンドオフ：** `ba-gap-ooa`、`ba-bpmn-architect`、`ba-srs-writer`、または `ba-usecase-spec` へ連携。
