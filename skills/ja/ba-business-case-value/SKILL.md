---
name: ba-business-case-value
description: >-
  BABOK v3 ビジネスケース、設計オプション比較（タスク 7.5 自社開発 Create vs. パッケージ購入
  COTS vs. ハイブリッド＋要件割当）、財務分析（タスク 7.6 & 技法 10.20：ROI、NPV、IRR、
  投資回収期間 Payback、TCO）、加重意思決定マトリクス（10.16）、見積（10.19）、およびベンダー評価
  RFP スコアカード（10.49）を作成し、scripts/validate_business_case.py で検証する。
  「ビジネスケース」「ROI NPV IRR 投資対効果」「自社開発 vs 購入 build vs buy」「ベンダー評価 RFP」の依頼で使用する。
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: \"1.1.0\"
  category: strategy-analysis
  sdlc_phase: phase-2-analysis
---

# BABOK v3 ビジネスケース・設計オプション・財務価値スペシャリスト（タスク 7.5–7.6）

## 目的と適用コンテキスト
**BABOK® Guide v3 タスク 7.5（設計オプション定義）**・**7.6（潜在価値分析とソリューション推奨）** を実行し、TCO・ROI・NPV・IRR・Payback および重み合計 `100%` の加重評価マトリクスによって経営層の投資判断を客観的に支援します。

### 同梱リソース（5 コンポーネント構成）
- **ビジネスケーステンプレート：** [templates/business-case-options-template.md](./templates/business-case-options-template.md)
- **財務計算式・RFP 評価規範：** [references/babok-financial-options-guide.md](./references/babok-financial-options-guide.md)
- **実例（eKYC ビジネスケース）：** [references/worked-example-ekyc-business-case.md](./references/worked-example-ekyc-business-case.md)
- **静的財務計算式設定：** [assets/financial-formulas-config.json](./assets/financial-formulas-config.json)
- **決定論的検証スクリプト：** [scripts/validate_business_case.py](./scripts/validate_business_case.py)

### 使用しないケース（ネガティブルーティング）
- **現行／将来 SWOT・BACCM 戦略分析** → `ba-strategy-analysis` を使用。
- **リリース後の実績 KPI 評価** → `ba-solution-evaluation` を使用。

## ワークフロー
1. **`>= 2` 案の設計オプション＋現状維持ベースライン（`OPT-00`）の定義（7.5）。**
2. **財務分析（10.20）：** TCO、ROI、NPV、IRR、Payback Period を定量比較。
3. **加重意思決定マトリクス＆ベンダー評価（10.16 & 10.49）：** 重み合計を必ず **`100%`** とする。
4. **ソリューション推奨（7.6）：** [references/babok-financial-options-guide.md](./references/babok-financial-options-guide.md) を参照。
5. **決定論的スクリプト検証：**
   ```bash
   python3 ./scripts/validate_business_case.py <path/to/business-case.md>
   ```

## Anti-Patterns・禁止事項
- **1 案だけ提示して「現状維持（Do Nothing）」との比較を省かない。**
- **加重評価マトリクスの重み合計を `100%` からズレさせない。**
- **未確定の見積や割引率を捏造せず `[要確認]` と明記する。**

## 期待される成果物
1. [scripts/validate_business_case.py](./scripts/validate_business_case.py) 検証済みのビジネスケース・ソリューション推奨書。
2. **次工程ハンドオフ：** 承認案に基づき `ba-brd-writer` および `ba-srs-writer` へ連携。
