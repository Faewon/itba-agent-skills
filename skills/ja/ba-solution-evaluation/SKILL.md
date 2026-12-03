---
name: ba-solution-evaluation
description: >-
  BABOK v3 第 8 章の全 5 タスク（性能測定 8.1、性能分析 8.2、ソリューション制限評価 8.3: SLIM-xx、
  エンタープライズ制限評価 8.4: ELIM-xx 文化・組織・運用、価値向上アクション推奨 8.5：最適化・
  組織変革・廃止およびサンクコスト規律）を 4 視点バランススコアカード（10.3）で実行し、
  scripts/validate_solution_eval.py で検証する。「ソリューション評価」「リリース後 KPI 評価」
  「バランススコアカード」「ソリューション制限 SLIM」「エンタープライズ制限 ELIM」「価値実現評価」の依頼で使用する。
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: \"1.1.0\"
  category: solution-evaluation
  sdlc_phase: phase-8-post-launch
---

# BABOK v3 リリース後ソリューション評価・価値実現スペシャリスト（第 8 章）

## 目的と適用コンテキスト
本番リリース後（またはパイロット導入後）に **BABOK® Guide v3 第 8 章の全 5 タスク（`8.1`–`8.5`）** を遂行します。**4 視点バランススコアカード（`10.3`）** で目標対実績の差異を分析し、内部の **ソリューション制限（`SLIM-xx`）** と外部の **エンタープライズ制限（`ELIM-xx`）** を明確分離したうえで、**サンクコスト（埋没費用）** に囚われない合理的な価値向上提言を行います。

### 同梱リソース（5 コンポーネント構成）
- **ソリューション評価テンプレート：** [templates/solution-evaluation-template.md](./templates/solution-evaluation-template.md)
- **BABOK 第 8 章・BSC 規範：** [references/babok-solution-evaluation-guide.md](./references/babok-solution-evaluation-guide.md)
- **実例（eKYC 90 日評価）：** [references/worked-example-ekyc-postlaunch-eval.md](./references/worked-example-ekyc-postlaunch-eval.md)
- **バランススコアカード設定：** [assets/balanced-scorecard-config.json](./assets/balanced-scorecard-config.json)
- **決定論的検証スクリプト：** [scripts/validate_solution_eval.py](./scripts/validate_solution_eval.py)

### 使用しないケース（ネガティブルーティング）
- **リリース前の受入テスト（UAT）** → `ba-uat-test-suite` を使用。
- **開発前の投資対効果ビジネスケース** → `ba-business-case-value` を使用。

## ワークフロー
1. **4 視点バランススコアカードによる測定・分析（8.1, 8.2, 10.3）：** 財務・顧客・業務プロセス・学習と成長の目標 vs. 実績差異を定量記載。
2. **ソリューション制限（`SLIM-xx` — 8.3）** と **エンタープライズ制限（`ELIM-xx` — 8.4）** の分離評価。
3. **価値向上アクション推奨（8.5）：** サンクコストを除外し、最適化・組織変革・廃止（Retire Solution）を客観提言（[references/babok-solution-evaluation-guide.md](./references/babok-solution-evaluation-guide.md) 参照）。
4. **決定論的スクリプト検証：**
   ```bash
   python3 ./scripts/validate_solution_eval.py <path/to/solution-evaluation.md>
   ```

## Anti-Patterns・禁止事項
- **ソフトウェア不具合だけを見てエンタープライズ制限（`ELIM-xx`：文化・評価制度・運用）を見落とさない。**
- **サンクコストの誤謬（Sunk Cost Fallacy）で低価値システムへ追加投資を続けない。**
- **バランススコアカード 4 視点のいずれかを欠落させない。**

## 期待される成果物
1. [scripts/validate_solution_eval.py](./scripts/validate_solution_eval.py) 検証済みのリリース後ソリューション評価報告書。
2. **次工程ハンドオフ：** 承認された改善案を `ba-change-request-impact` または次期 `ba-strategy-analysis` へ連携。
