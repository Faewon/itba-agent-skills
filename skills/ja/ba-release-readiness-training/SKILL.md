---
name: ba-release-readiness-training
description: >-
  本番稼働準備・運用引継ぎに使用してください。本番リリース運用準備レビュー（ORR-xx）チェック
  リスト、カナリア・フィーチャーフラグ段階展開とキルスイッチ切り戻し計画、役割別運用手順書（SOP
  ）とユーザー研修計画、ハイパーケア（Hypercare）L1/L2/L3 エスカレーション
  SLA、Go/No-Go 承認サインオフを作成します。データ移行 ETL
  マッピング（ba-data-migration-cutover）や
  UAT（ba-uat-test-suite）には使用しないでください。
license: MIT
compatibility: Designed for AI coding agents supporting the agentskills.io 5-component specification
metadata:
  author: itba-agent-skills
  version: "1.1.0"
  language: ja
  category: business-analysis
---

# リリース準備・SOP・研修・ハイパーケア計画（`ORR-xx`）

## このスキルを使用しないケース
- レガシーデータ移行 ETL と `0.00` 残高突合 -> `ba-data-migration-cutover` を使用。
- UAT テストケースと RTM サインオフ -> `ba-uat-test-suite` を使用。
- リリース 90 日後のバランストスコアカード評価 -> `ba-solution-evaluation` を使用。

## 入力ディスカバリーゲート
(1) 本番切替ウィンドウと段階展開コホート、(2) SOP・研修対象ロール、(3) ハイパーケア期間（`14〜30 日`）、(4) Go/No-Go 決裁者を確認します。未確定項目は `[要確認]`。

## 実行ワークフロー
1. **運用準備レビュー（`ORR-xx`）：** [references/orr-hypercare-sop-guide.md](./references/orr-hypercare-sop-guide.md) と [assets/orr-readiness-checklist.json](./assets/orr-readiness-checklist.json) に従い監視・権限・手順書・承認を網羅します。
2. **カナリア展開・フィーチャーフラグ・キルスイッチ：** [templates/release-readiness-template.md](./templates/release-readiness-template.md) に `5% -> 25% -> 100%` 段階展開と即時停止閾値を定義します。
3. **役割別 SOP・研修・ハイパーケア L1/L2/L3 SLA：** [references/worked-example-ekyc-golive-orr.md](./references/worked-example-ekyc-golive-orr.md) を参照し応答目標を定量化します。
4. **決定論的検証ゲート：**
   ```bash
   python3 ./scripts/validate_release_readiness.py <path/to/release-readiness.md>
   ```

## Anti-Patterns・禁止事項
- **フィーチャーフラグ／キルスイッチなしで 100% ビッグバン公開しない。**
- **L1 ヘルプデスクおよび運用部門の SOP 研修を省略しない。**
- **ハイパーケアの応答 SLA（`P1 <= 15 分` 等）を未定量にしない。**
- **リリース日や承認者氏名を捏造しない：** `[要確認]` を明記します。

## 期待される成果物
1. [scripts/validate_release_readiness.py](./scripts/validate_release_readiness.py) 検証済みのリリース準備・SOP・ハイパーケア計画書（`ORR-xx`）。
