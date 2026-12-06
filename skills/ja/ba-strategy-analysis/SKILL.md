---
name: ba-strategy-analysis
description: >-
  「戦略分析」「BACCM」「SWOT分析」「根本原因分析
  なぜなぜ分析」「ビジネスモデルキャンバス」「組織準備度」「移行要件
  TRN」の依頼で使用する。BABOK v3 戦略アナリシスを実行し、BACCM 6中核概念（変革
  、ニーズ、ソリューション、ステークホルダー、価値、コンテキスト）、現行分析（6.1）、将来像定義
  （6.2）、ビジネスモデルキャンバス、SWOT 4象限分析、ビジネスケイパビリティマップ（CAP
  -xx）、根本原因分析（なぜなぜ分析・特性要因図）、組織準備度評価、変革戦略（6.4）、および一
  時的な移行要件（TRN-xx）を策定し、scripts/validate_strategy_an
  alysis.py で検証する。
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: "1.1.0"
  category: strategy-analysis
  sdlc_phase: phase-0-strategy
---

# BABOK v3 戦略アナリシス・BACCM・変革戦略スペシャリスト（第 2 & 6 章）

## 目的と適用コンテキスト
機能仕様へ飛びつく前に **BABOK® Guide v3 第 2 章（BACCM™・移行要件）** および **第 6 章（タスク `6.1`, `6.2`, `6.4`）** に基づき、真のビジネスニーズと根本原因を特定し、現行から将来像へ安全に移行するための **移行要件（`TRN-xx`）** を定義します。

### 同梱リソース（5 コンポーネント構成）
- **戦略分析テンプレート：** [templates/strategy-analysis-template.md](./templates/strategy-analysis-template.md)
- **BACCM・SWOT・RCA・準備度ガイド：** [references/babok-strategy-baccm-guide.md](./references/babok-strategy-baccm-guide.md)
- **実例（eKYC 戦略分析）：** [references/worked-example-ekyc-strategy.md](./references/worked-example-ekyc-strategy.md)
- **静的戦略設定：** [assets/baccm-strategy-config.json](./assets/baccm-strategy-config.json)
- **決定論的検証スクリプト：** [scripts/validate_strategy_analysis.py](./scripts/validate_strategy_analysis.py)

### 使用しないケース（ネガティブルーティング）
- **ROI / NPV / TCO 財務試算・ベンダー RFP 評価** → `ba-business-case-value` を使用。
- **定量リスク登録簿（`RSK-xx`）** → `ba-risk-analysis` を使用。

## ワークフロー
1. **BACCM™ 6 中核概念の整理：** 変革・ニーズ・ソリューション・ステークホルダー・価値・コンテキストを全記載。
2. **現行分析・根本原因分析・SWOT（6.1, 10.40, 10.46）：** なぜなぜ分析（5 Whys）／特性要因図（フィッシュボーン）と SWOT 4 象限（強み・弱み・機会・脅威）を明記。
3. **将来像・組織準備度評価・移行要件（6.2, 6.4）：** 移行期間のみ必要な **移行要件（`TRN-xx`：教育、並行稼働、データ移行準備）** を定義（[references/babok-strategy-baccm-guide.md](./references/babok-strategy-baccm-guide.md) 参照）。
4. **決定論的スクリプト検証：**
   ```bash
   python3 ./scripts/validate_strategy_analysis.py <path/to/strategy-analysis.md>
   ```

## Anti-Patterns・禁止事項
- **根本原因分析を行わずに IT 機能一覧へ飛びつかない。**
- **移行要件（`TRN-xx`）および組織準備度評価を省略しない。**
- **根拠のない数値・市場シェアを捏造せず `[要確認]` を付与する。**

## 期待される成果物
1. [scripts/validate_strategy_analysis.py](./scripts/validate_strategy_analysis.py) 検証済みの戦略分析・変革戦略書。
2. **次工程ハンドオフ：** `ba-risk-analysis`、`ba-business-case-value`、または `ba-brd-writer` へ連携。
