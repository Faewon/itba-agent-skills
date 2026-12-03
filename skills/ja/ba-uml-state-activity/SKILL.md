---
name: ba-uml-state-activity
description: >-
  PlantUML により単一オブジェクトの完全ライフサイクルを網羅する UML 状態遷移図
  （Pending、UnderReview、Approved、Rejected、Expired、Cancelled）およびスイムレーン付き
  アクティビティ図を作成し、行き止まり状態や到達不能状態を決定論的グラフ検証で防止する。
  「状態遷移図」「ステートマシン図」「ライフサイクル図」「アクティビティ図」「PlantUML 状態図」の依頼で使用する。
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: \"1.1.0\"
  category: behavioral-modeling
  sdlc_phase: phase-3-functional-spec
---

# UML 状態遷移図・アクティビティ図スペシャリスト（PlantUML）

## 目的と適用コンテキスト
業務エンティティ（申込、注文、返金、チケット等）の **完全な状態ライフサイクル（State Machine）** および複雑な処理分岐の **スイムレーン・アクティビティ図** を PlantUML でモデリングし、不正遷移やゾンビ滞留状態を設計段階で根絶します。

### 同梱リソース（5 コンポーネント構成）
- **状態遷移図テンプレート：** [templates/state-template.puml](./templates/state-template.puml)
- **アクティビティ図テンプレート：** [templates/activity-template.puml](./templates/activity-template.puml)
- **PlantUML モデリング規範：** [references/plantuml-state-activity.md](./references/plantuml-state-activity.md)
- **PlantUML テーマ設定：** [assets/plantuml-theme.cfg](./assets/plantuml-theme.cfg)
- **決定論的状態図検証スクリプト：** [scripts/validate_state_puml.py](./scripts/validate_state_puml.py)

### 使用しないケース（ネガティブルーティング）
- **BPMN 2.0 `.drawio` 業務プロセス図** → `ba-bpmn-architect` を使用。
- **API マイクロサービス間シーケンス図** → `ba-api-integration-spec` を使用。

## ワークフロー

1. **単一対象オブジェクトの決定と全状態列挙：** 初期状態、中間審査状態、再提出状態、終了状態（承認・却下・失効・取消）を漏れなく定義します。
2. **遷移イベント・ガード条件の明記：** 初期疑似状態 `[*]` から全状態へ到達でき、すべての中間状態が終了疑似状態 `[*]` へ抜ける経路を持つよう設計します（[references/plantuml-state-activity.md](./references/plantuml-state-activity.md) 参照）。
3. **決定論的グラフ検証：**
   ```bash
   python3 ./scripts/validate_state_puml.py <path/to/state.puml>
   ```

## Anti-Patterns・禁止事項
- **行き止まり状態（Dead-End State）を残さない：** すべての中間状態にタイムアウト失効または終了遷移を設けます。
- **複数オブジェクトの状態を 1 枚の状態遷移図に混在させない。**
- **イベント名やガード条件のない無ラベル矢印を引かない。**

## 期待される成果物
1. [scripts/validate_state_puml.py](./scripts/validate_state_puml.py) 検証済みの `.puml` 状態遷移図（および必要に応じたアクティビティ図）。
2. **次工程ハンドオフ：** `ba-erd-data-model` のステータス enum 定義および `ba-api-integration-spec` へ連携。
