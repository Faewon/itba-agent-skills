---
name: ba-decision-rules-model
description: >-
  「DMN デシジョンテーブル」「意思決定モデリング」「業務ルール分析」「定義ルールと行動ルール」
  「ヒットポリシー」「DFD データフロー図」の依頼で使用する。BABOK v3
  業務ルール分析（10.9：定義ルール vs. 行動ルール）、DMN
  意思決定モデリング（10.17：ヒットポリシー
  Unique/First/Priority/Collect
  付きデシジョンテーブル）、概念モデル（10.11）、およびデータフロー図
  DFD（10.13：コンテキスト・レベル0
  DFD）を作成し、scripts/validate_decision_rules.py
  で検証する。
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: "1.1.0"
  category: business-analysis
  sdlc_phase: phase-3-functional-spec
---

# BABOK v3 意思決定モデリング（DMN）・業務ルール・概念モデル・DFD スペシャリスト

## 目的と適用コンテキスト
**BABOK® Guide v3 第 10 章** の 4 大ルール・データ流技法（**業務ルール分析 `10.9`**、**DMN デシジョンテーブル `10.17`**、**概念モデル `10.11`**、**データフロー図 DFD `10.13`**）で、複雑な判定・料金・ルーティング条件を曖昧さゼロで仕様化します。

### 同梱リソース（5 コンポーネント構成）
- **ルール・DMN・DFD テンプレート：** [templates/decision-rules-model-template.md](./templates/decision-rules-model-template.md)
- **DMN・ルール・DFD 規範：** [references/babok-dmn-rules-dfd-guide.md](./references/babok-dmn-rules-dfd-guide.md)
- **実例（eKYC DMN テーブル）：** [references/worked-example-credit-dmn.md](./references/worked-example-credit-dmn.md)
- **静的ヒットポリシー設定：** [assets/dmn-hit-policies.json](./assets/dmn-hit-policies.json)
- **決定論的検証スクリプト：** [scripts/validate_decision_rules.py](./scripts/validate_decision_rules.py)

### 使用しないケース（ネガティブルーティング）
- **BPMN 2.0 `.drawio` 業務プロセス図** → `ba-bpmn-architect` を使用。
- **物理 3NF ERD 設計** → `ba-erd-data-model` を使用。

## ワークフロー
1. **業務ルール（`BR-xx`）を定義ルール vs. 行動ルールへ分類（10.9）。**
2. **DMN デシジョンテーブル（`DMN-xx`）の作成（10.17）：** ヒットポリシー（`Unique / First / Priority / Any / Collect / Rule Order`）と入力／出力列を明記。
3. **DFD（外部エンティティ・プロセス・データストア・データフロー）または概念モデルの記載：** [references/babok-dmn-rules-dfd-guide.md](./references/babok-dmn-rules-dfd-guide.md) 参照。
4. **決定論的スクリプト検証：**
   ```bash
   python3 ./scripts/validate_decision_rules.py <path/to/decision-rules.md>
   ```

## Anti-Patterns・禁止事項
- **多条件の判定ロジックを散文に埋め込まず、必ず DMN テーブル化する。**
- **DMN ヒットポリシー宣言を省略しない。**
- **DFD でプロセスを介さず外部エンティティ間やデータストア間を直接接続しない。**

## 期待される成果物
1. [scripts/validate_decision_rules.py](./scripts/validate_decision_rules.py) 検証済みの業務ルール・DMN・DFD 仕様書。
2. **次工程ハンドオフ：** `ba-srs-writer` および `ba-uat-test-suite` へ連携。
