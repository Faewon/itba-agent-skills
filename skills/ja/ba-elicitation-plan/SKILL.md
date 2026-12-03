---
name: ba-elicitation-plan
description: >-
  ステークホルダーへのインタビューや要件ワークショップ開催前に、体系的なヒアリング計画
  （Elicitation Plan）、事前資料分析とギャップ記録（Pre-Interview Document Gap Log）、
  BABOK 要件抽出技法の選定マトリクス、および役割別のオープンクエスチョン質問集
  （スポンサー、運用・リスク・コンプライアンス、IT・基幹システム）を作成する。
  「ヒアリング項目を準備」「要件聴取計画を作成」「インタビューガイド作成」「事前資料分析」
  「業務部門に何を聞くべきか」「elicitation plan」の依頼で使用する。
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: \"1.1.0\"
  category: discovery-elicitation
  sdlc_phase: phase-1-initiation
---

# ヒアリング計画・役割別インタビューガイドスペシャリスト

## 目的と適用コンテキスト
会議やインタビューの前に既存資料から事実と情報ギャップ（`DG-xx`）を抽出し、BABOK 準拠の最適な抽出技法を選定したうえで、各ステークホルダーの職責に即した **オープンな深掘り質問集（`Q-xx`）** を設計します。

### 同梱リソース（5 コンポーネント構成）
- **ヒアリング計画テンプレート：** [templates/elicitation-plan-template.md](./templates/elicitation-plan-template.md)
- **BABOK 抽出技法ガイド：** [references/babok-elicitation-techniques.md](./references/babok-elicitation-techniques.md)
- **実例（eKYC ヒアリング計画）：** [references/worked-example-ekyc-elicitation.md](./references/worked-example-ekyc-elicitation.md)
- **BABOK 技法マトリクス設定：** [assets/babok-technique-matrix.json](./assets/babok-technique-matrix.json)
- **決定論的検証スクリプト：** [scripts/validate_elicitation_plan.py](./scripts/validate_elicitation_plan.py)

### 使用しないケース（ネガティブルーティング）
- **会議実施後の議事録・決定事項・確認メール作成** → `ba-meeting-minutes` を使用。
- **ステークホルダー 10 列登録簿作成** → `ba-stakeholder-scope` を使用。

## ワークフロー

1. **ヒアリング目的の明確化：** 補完すべき業務ゴール、ボトルネック、規制制約、外部連携条件を整理します。
2. **事前資料分析とギャップ記録（`DG-01..`）：** 現行 SOP・旧画面・規程類を精読し、既知の事実と未確認ギャップを分離します。
3. **セッション計画と BABOK 技法選定：** [assets/babok-technique-matrix.json](./assets/babok-technique-matrix.json) および [references/babok-elicitation-techniques.md](./references/babok-elicitation-techniques.md) を参照し、対象ロール別の技法と時間配分を設計します。
4. **役割別オープン質問集の作成（`Q-01..`）：**
   - スポンサー／PO、運用・コンプライアンス、IT・基幹の少なくとも 3 視点に分離し、「どのように…」「どのような条件で…」「具体的に説明してください」といったオープン質問を中心に構成します（Yes/No 閉鎖質問比率 `<= 40%`）。実例は [references/worked-example-ekyc-elicitation.md](./references/worked-example-ekyc-elicitation.md) を参照。
5. **決定論的スクリプト検証：**
   ```bash
   python3 ./scripts/validate_elicitation_plan.py <path/to/elicitation-plan.md>
   ```

## Anti-Patterns・禁止事項
- **Yes/No 形式の誘導質問を並べない：** 「承認ボタンは必要ですか？」ではなく「例外申請が起票から最終承認・却下に至るまでの判断基準と手順を具体的に教えてください」と尋ねます。
- **全ロールに同じ質問リストを使い回さない：** 経営層に API タイムアウト秒数を聞いたり、現場担当者に全社 ROI を聞いたりしてはなりません。
- **事前資料分析（Document Gap Log）なしで会議に臨まない。**

## 期待される成果物
1. [scripts/validate_elicitation_plan.py](./scripts/validate_elicitation_plan.py) 検証済みのヒアリング計画書・役割別質問集。
2. **次工程ハンドオフ：** 実施後、`ba-meeting-minutes` で議事録・`DEC-xx`・`OQ-xx` を確定。
