---
name: ba-gap-ooa
description: >-
  5つの観点（プロセス、システム、データ、外部連携、人員・運用・教育）による体系的な
  ITBA GAP分析（現行As-Is vs. 将来To-Be）および5ステップのオブジェクト指向分析
  （OOA：ドメインオブジェクト、属性、メソッド/振る舞い、関連、アクター、候補機能）を実行し、
  外部アクターとドメインオブジェクトを厳格に分離する。「GAP分析」「As-Is To-Be比較」
  「オブジェクト指向分析」「OOA」「ドメインモデル整理」「GAP analysis」の依頼で使用する。
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: \"1.1.0\"
  category: business-analysis
  sdlc_phase: phase-2-analysis
---

# 5 領域 GAP 分析・オブジェクト指向分析（OOA）スペシャリスト

## 目的と適用コンテキスト
業務分析フェーズ（Phase 2）において、現行（As-Is）と将来像（To-Be）の差分を **5 つの必須領域（プロセス／システム／データ／連携／人員・運用教育）** で漏れなく洗い出し、さらに **OOA ドメインオブジェクト分析** によって下流の BRD・ERD・状態遷移図・API 設計の基盤を確立します。

### 同梱リソース（5 コンポーネント構成）
- **GAP & OOA テンプレート：** [templates/gap-ooa-template.md](./templates/gap-ooa-template.md)
- **5 領域 GAP・OOA ガイド：** [references/gap-5-dimensions-ooa.md](./references/gap-5-dimensions-ooa.md)
- **静的ルール設定：** [assets/gap-ooa-rules-config.json](./assets/gap-ooa-rules-config.json)
- **決定論的検証スクリプト：** [scripts/validate_gap_ooa.py](./scripts/validate_gap_ooa.py)

### 使用しないケース（ネガティブルーティング）
- **BPMN 2.0 `.drawio` 業務フロー作成** → `ba-bpmn-architect` を使用。
- **物理型・正規化レベルの ERD・データ辞書作成** → `ba-erd-data-model` を使用。

## ワークフロー

1. **5 領域 GAP 分析表の作成（`GAP-01..`）：**
   - [references/gap-5-dimensions-ooa.md](./references/gap-5-dimensions-ooa.md) の 5 領域（① プロセス、② システム／機能、③ データ、④ 外部連携、⑤ 人員・運用・トレーニング）すべてを網羅し、As-Is・To-Be・ギャップ・対応施策を記載します。

2. **5 ステップ OOA ドメインオブジェクト分析：**
   - **外部アクター（Actors）とドメインオブジェクト（Domain Objects）の明確な分離：** 人間ロールや外部システムはアクター、システム内部で状態管理・永続化される業務実体がオブジェクトです。
   - **属性（Attributes）とメソッド／振る舞い（Methods / Behaviors）の必須記載：** すべてのドメインオブジェクトに非空の属性と振る舞いを定義します。

3. **決定論的スクリプト検証：**
   ```bash
   python3 ./scripts/validate_gap_ooa.py <path/to/gap-ooa.md>
   ```

## Anti-Patterns・禁止事項
- **システム機能だけ比較してデータ・連携・運用教育のギャップを落とさない。**
- **アクター（利用者や外部機関）をドメインオブジェクト表へ混在させない。**
- **OOA オブジェクトの属性またはメソッド列を空欄にしない。**

## 期待される成果物
1. [scripts/validate_gap_ooa.py](./scripts/validate_gap_ooa.py) 検証済みの 5 領域 GAP 分析・OOA モデル文書。
2. **次工程ハンドオフ：** `ba-bpmn-architect`、`ba-brd-writer`、または `ba-erd-data-model` へ進みます。
