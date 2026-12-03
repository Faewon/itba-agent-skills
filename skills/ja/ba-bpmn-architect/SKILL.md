---
name: ba-bpmn-architect
description: >-
  BPMN 2.0 準拠の業務プロセス図（ホワイトボックスプール vs. ブラックボックスプール、
  スイムレーン、実線シーケンスフロー vs. 破線メッセージフロー、バランスゲートウェイ）を設計し、
  ./scripts/validate_drawio_xml.py で検証された編集可能な Draw.io（.drawio mxGraphModel XML）
  として出力する。「BPMN 2.0 作成」「業務フロー図」「スイムレーン図」「drawio XML」の依頼で使用する。
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: \"1.1.0\"
  category: process-modeling
  sdlc_phase: phase-2-analysis
---

# BPMN 2.0 業務プロセスアーキテクト（Draw.io XML 出力）

## 目的と適用コンテキスト
部門横断・システム横断の業務プロセスを OMG BPMN 2.0 厳格準拠の **スイムレーン図** として設計し、Draw.io / diagrams.net でそのまま開いて編集できる `.drawio` XML ファイルを出力します。

### 同梱リソース（5 コンポーネント構成）
- **BPMN `.drawio` テンプレート：** [templates/bpmn-starter.drawio](./templates/bpmn-starter.drawio)
- **BPMN 2.0 & Draw.io XML 規則：** [references/bpmn-drawio-rules.md](./references/bpmn-drawio-rules.md)
- **静的スタイル設定：** [assets/drawio-bpmn-styles.json](./assets/drawio-bpmn-styles.json)
- **決定論的 XML 検証スクリプト：** [scripts/validate_drawio_xml.py](./scripts/validate_drawio_xml.py)

### 使用しないケース（ネガティブルーティング）
- **単一オブジェクトの状態遷移図** → `ba-uml-state-activity` を使用。
- **API マイクロサービス間シーケンス図** → `ba-api-integration-spec` を使用。

## ワークフロー

1. **プールとスイムレーンの設計：** 自社管理領域をホワイトボックスプール（顧客アプリ／運用管理画面などのレーン分割）、外部ベンダーをブラックボックスプールとして分離します。
2. **フロー種別とゲートウェイの厳守：** 同一プール内は実線シーケンスフロー、プール間通信は破線メッセージフロー（`dashed=1`）のみ使用し、全 XOR 分岐に出口条件ラベルを付与します。
3. **Draw.io XML の出力：** [templates/bpmn-starter.drawio](./templates/bpmn-starter.drawio) と [references/bpmn-drawio-rules.md](./references/bpmn-drawio-rules.md) に従い、重複 ID や宙ぶらりんエッジのない XML を生成します。
4. **決定論的 XML 検証：**
   ```bash
   python3 ./scripts/validate_drawio_xml.py <path/to/process.drawio>
   ```

## Anti-Patterns・禁止事項
- **プールをまたいで実線シーケンスフローを引かない：** 外部システム間は必ず破線メッセージフローを使用します。
- **終了イベントへ繋がらない行き止まりタスクを残さない。**
- **ゲートウェイの分岐矢印から条件ラベルを省かない。**
- **XML 内の `&` 未エスケープや重複 `mxCell id` を混入させない。**

## 期待される成果物
1. [scripts/validate_drawio_xml.py](./scripts/validate_drawio_xml.py) 検証済みの `.drawio` BPMN 2.0 ファイル。
2. **次工程ハンドオフ：** `ba-brd-writer` または `ba-usecase-spec` へ連携。
