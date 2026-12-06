---
name: ba-planning-governance
description: >-
  「BA アプローチ計画」「BA
  ガバナンス」「要件情報管理」「要件アーキテクチャ」「要件再利用」「BA
  KPI」の依頼で使用する。BABOK v3 に準拠したビジネスアナリシス計画・ガバナンス・情報管
  理・要件アーキテクチャ計画を策定する。予測型／適応型／ハイブリッド型 BA アプローチ（3.1）
  、意思決定・変更管理・承認ガバナンス（3.3）、トレーサビリティ／属性／再利用の情報管理（3.4
  ）、BA パフォーマンス指標と教訓（3.5）、および要件ビューポイント（7.4）を網羅し、scr
  ipts/validate_ba_plan.py で検証する。
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: "1.1.0"
  category: planning-governance
  sdlc_phase: phase-0-planning
---

# BABOK v3 BA 計画・ガバナンス・要件アーキテクチャスペシャリスト（第 3 章 & 7.4）

## 目的と適用コンテキスト
要件聴取に着手する前に **BABOK® Guide v3 第 3 章（BA 計画とモニタリング）** および **タスク 7.4（要件アーキテクチャ定義）** を確立し、予測型／適応型／ハイブリッド型アプローチ、承認ガバナンス、トレーサビリティ・再利用方針および BA パフォーマンス指標を明確化します。

### 同梱リソース（5 コンポーネント構成）
- **計画・ガバナンステンプレート：** [templates/ba-planning-governance-template.md](./templates/ba-planning-governance-template.md)
- **BABOK BAPM・アーキテクチャ規範：** [references/babok-bapm-governance-guide.md](./references/babok-bapm-governance-guide.md)
- **実例（eKYC BA 計画）：** [references/worked-example-ekyc-ba-plan.md](./references/worked-example-ekyc-ba-plan.md)
- **静的ガバナンス設定：** [assets/ba-governance-config.json](./assets/ba-governance-config.json)
- **決定論的検証スクリプト：** [scripts/validate_ba_plan.py](./scripts/validate_ba_plan.py)

### 使用しないケース（ネガティブルーティング）
- **10 列ステークホルダー登録簿の作成** → `ba-stakeholder-scope` を使用。
- **BACCM・SWOT・移行要件の戦略分析** → `ba-strategy-analysis` を使用。

## ワークフロー
1. **BA アプローチの選定（3.1）：** 予測型・適応型・ハイブリッド型を明示し、成果物の厳格度とタイミングを定義。
2. **BA ガバナンスの策定（3.3）：** 意思決定権限、変更管理（CCB）、優先順位付け方針、正式承認フローを明記。
3. **情報管理＆要件アーキテクチャ（3.4, 5.2, 7.4）：** 4 種の追跡関係（`Derive / Depends / Satisfy / Validate`）、属性、再利用リポジトリ、ビューポイントを定義。
4. **BA パフォーマンス指標＆教訓（3.5）：** [references/babok-bapm-governance-guide.md](./references/babok-bapm-governance-guide.md) および [references/worked-example-ekyc-ba-plan.md](./references/worked-example-ekyc-ba-plan.md) を参照。
5. **決定論的スクリプト検証：**
   ```bash
   python3 ./scripts/validate_ba_plan.py <path/to/ba-plan.md>
   ```

## Anti-Patterns・禁止事項
- **予測型 vs. 適応型アプローチを決めずにヒアリングへ突入しない。**
- **承認権限や要件属性・再利用方針を曖昧なまま放置しない。**
- **未確定の日程・ツールを捏造せず `[要確認]` と明記する。**

## 期待される成果物
1. [scripts/validate_ba_plan.py](./scripts/validate_ba_plan.py) 検証済みの BA 計画・ガバナンス定義書。
2. **次工程ハンドオフ：** `ba-strategy-analysis` および `ba-stakeholder-scope` へ連携。
