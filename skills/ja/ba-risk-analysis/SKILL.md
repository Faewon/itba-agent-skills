---
name: ba-risk-analysis
description: >-
  「リスク分析」「リスク登録簿」「リスク対策」「RAID
  ログ」「前提・制約一覧」の依頼で使用する。BABOK v3 タスク
  6.3（リスク評価）および技法 10.38（リスク分析と管理）に基づき、発生確率×影響度のスコア
  算出付きリスク登録簿（RSK-xx）、リスク許容度、BABOK 公式 5 対応策（回避、転嫁、低
  減、受容、強化）、担当者名、および前提（ASM-xx）・制約（CON-xx）・依存（DEP-xx
  ）RAID ログを作成し、scripts/validate_risk_register.py
  で検証する。
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: "1.1.0"
  category: risk-governance
  sdlc_phase: phase-0-strategy
---

# BABOK v3 リスク評価・RAID 登録簿スペシャリスト（タスク 6.3 & 技法 10.38）

## 目的と適用コンテキスト
価値実現を脅かす不確実性を **発生確率 × 影響度 = スコア** で定量評価し、**リスク許容度** に照らして **BABOK 公式 5 対応策（回避／転嫁／低減／受容／強化）** と担当者を割り当てます。

### 同梱リソース（5 コンポーネント構成）
- **リスク登録簿テンプレート：** [templates/risk-register-template.md](./templates/risk-register-template.md)
- **スコア算出・5 対応策規範：** [references/babok-risk-treatments-guide.md](./references/babok-risk-treatments-guide.md)
- **実例（eKYC リスク評価）：** [references/worked-example-ekyc-risks.md](./references/worked-example-ekyc-risks.md)
- **静的スコアマトリクス設定：** [assets/risk-scoring-matrix.json](./assets/risk-scoring-matrix.json)
- **決定論的検証スクリプト：** [scripts/validate_risk_register.py](./scripts/validate_risk_register.py)

### 使用しないケース（ネガティブルーティング）
- **承認済みベースライン後の 6 層変更影響分析** → `ba-change-request-impact` を使用。

## ワークフロー
1. **リスク許容度（Risk Tolerance）の明示。**
2. **定量リスク登録簿（`RSK-01..`）の作成：** 発生確率（1-5）× 影響度（1-5）= スコア、5 対応策、緩和策、実名担当者を記載。
3. **前提（`ASM-xx`）・制約（`CON-xx`）・依存（`DEP-xx`）の分離記載：** [references/babok-risk-treatments-guide.md](./references/babok-risk-treatments-guide.md) を参照。
4. **決定論的スクリプト検証：**
   ```bash
   python3 ./scripts/validate_risk_register.py <path/to/risk-register.md>
   ```

## Anti-Patterns・禁止事項
- **対応策や担当者名のないリスク一覧を作らない。**
- **発生確率 × 影響度 ≠ スコア の計算ミスを残さない。**
- **未検証の前提（`ASM-xx`）と絶対制約（`CON-xx`）を混同しない。**

## 期待される成果物
1. [scripts/validate_risk_register.py](./scripts/validate_risk_register.py) 検証済みのリスク登録簿・RAID ログ。
2. **次工程ハンドオフ：** `ba-strategy-analysis` および `ba-business-case-value` へ連携。
