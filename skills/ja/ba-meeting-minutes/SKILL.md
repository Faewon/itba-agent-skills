---
name: ba-meeting-minutes
description: >-
  「議事録作成」「MoM整理」「打ち合わせメモまとめ」「顧客確認メール作成」「meeting mi
  nutes」の依頼で使用する。要件ヒアリングの生メモや会議文字起こしを、出席者・現行/将来サマリ
  ー（As-Is/To-Be）・番号付き決定事項（DEC-xx）・担当者名と具体的な期日を持つアク
  ションアイテム・未決課題（OQ-xx）・顧客向け確認メール文案を備えた監査可能なITBA議事録（
  MoM）へ変換する。
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: "1.1.0"
  category: discovery-elicitation
  sdlc_phase: phase-1-initiation
---

# ITBA 議事録（MoM）・確認メール作成スペシャリスト

## 目的と適用コンテキスト
散らばった打ち合わせメモや録音文字起こしから、後日の言った・言わないを防ぐ **監査可能な正式議事録（MoM）** を作成します。「決定事項（`DEC-xx`）」と「未決事項（`OQ-xx`）」を厳格に分離し、全アクションアイテムに **実名担当者＋具体的な期日** を付与し、合意形成を完結させる **顧客向け確認メール文案** まで一括生成します。

### 同梱リソース（5 コンポーネント構成）
- **議事録テンプレート：** [templates/mom-template.md](./templates/mom-template.md)
- **議事録ガバナンス規範：** [references/elicitation-template.md](./references/elicitation-template.md)
- **実例（eKYC 議事録）：** [references/worked-example-mom.md](./references/worked-example-mom.md)
- **静的ガバナンス設定：** [assets/mom-governance-config.json](./assets/mom-governance-config.json)
- **決定論的検証スクリプト：** [scripts/validate_mom.py](./scripts/validate_mom.py)

### 使用しないケース（ネガティブルーティング）
- **会議前の質問票・調査計画の作成** → `ba-elicitation-plan` を使用。
- **正式な BRD 要件定義書の執筆** → `ba-brd-writer` を使用。

## ワークフロー

1. **会議メタデータと As-Is / To-Be 要約の整理：** 日時、出席者、現行課題、将来像を構造化（不明点は `[要確認]`）。
2. **決定事項（`DEC-01..`）とオープン課題（`OQ-01..`）の厳格分離：** 権限者が合意したもののみ `DEC-xx` とし、持ち帰りや要調整事項は `OQ-xx` へ記録します。
3. **アクションアイテム表の作成：** 全行に **具体的な担当者名**（抽象的なチーム名のみ禁止）と **具体的な期日**（`YYYY-MM-DD` または `MM月DD日`、不明時は `[要確認]`。「なるべく早く」「来週」「ASAP」禁止）を記載します。
4. **顧客向け確認メール文案の作成：** [references/elicitation-template.md](./references/elicitation-template.md) および [references/worked-example-mom.md](./references/worked-example-mom.md) に沿い、件名・決定事項サマリー・回答期限（例：2 営業日以内）を明記します。
5. **決定論的スクリプト検証：**
   ```bash
   python3 ./scripts/validate_mom.py <path/to/mom.md>
   ```

## Anti-Patterns・禁止事項
- **曖昧な期限を書かない：** 「なるべく早く」「来週」「ASAP」「未定」は厳禁。具体的な日付または `[要確認]` を使用します。
- **抽象的な部署名・チーム名だけを担当者にしない：** 「開発チーム」「運用チーム」ではなく個人名・明確な役割を記載します。
- **未合意の提案を決定事項（`DEC-xx`）に混ぜない。**
- **確認メール文案を省略しない。**

## 期待される成果物
1. [scripts/validate_mom.py](./scripts/validate_mom.py) 検証済みの議事録と確認メール文案。
2. **次工程ハンドオフ：** 確定した `DEC-xx` を基に `ba-gap-ooa`、`ba-bpmn-architect`、または `ba-brd-writer` へ進みます。
