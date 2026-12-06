# 実践例：B2B SaaS 経費精算承認システム（JA）

本ディレクトリは、**ステークホルダーからの依頼（Input）→ Agent Skills → 検証済み仕様書セット（Output）** の一連の成果物を示す日本語ショーケースです。

## 1. 入力プロンプト（Raw Stakeholder Brief）

> 「中堅企業向け B2B SaaS の経費精算承認システムを設計したい。従業員は領収書をアップロードして経費申請し、金額閾値に応じた多段階承認（申請者＝承認者の自己承認禁止・職務分掌 SoD）を経て会計システムへ仕訳連携する。金額は丸め誤差を防ぐ固定小数点型とし、戦略分析・BRD・ERD・状態遷移図・UAT・ソリューション評価まで一貫した仕様書を作成してほしい。」

## 2. 再現・検証コマンド

```bash
# 1. ドメイン別ブループリント生成
python3 scripts/itba.py blueprint "B2B SaaS expense approval ERP" -p "Expense Approval"

# 2. 品質スコアカード算出 & トレーサビリティ監査
python3 scripts/itba.py score examples/ja-expense-approval/
python3 scripts/itba.py audit examples/ja-expense-approval/
```

## 3. 生成された成果物（Output Artifacts）

| ファイル | 担当スキル | 概要 |
|---|---|---|
| [strategy-analysis.md](./strategy-analysis.md) | `ba-strategy-analysis` | 現状・将来像、BACCM 戦略分析 |
| [brd.md](./brd.md) | `ba-brd-writer` | 追跡可能な業務目標・業務ルール・機能要件・非機能要件 |
| [erd.puml](./erd.puml) | `ba-erd-data-model` | 第 3 正規形（3NF）論理 ERD |
| [lifecycle.puml](./lifecycle.puml) | `ba-uml-state-activity` | 経費申請のライフサイクル状態遷移図 |
| [use-cases.md](./use-cases.md) | `ba-usecase-spec` | ユースケース仕様（基本・代替・例外フロー） |
| [uat-cases.md](./uat-cases.md) | `ba-uat-test-suite` | 正常系・異常系・SoD 検証を含む UAT ケース |
| [solution-evaluation.md](./solution-evaluation.md) | `ba-solution-evaluation` | 導入後 KPI・価値実現評価 |
