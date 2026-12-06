---
name: ba-change-request-impact
description: >-
  「変更要求書」「CR 作成」「影響分析」「仕様変更評価」「ベースライン後変更」「change r
  equest」の依頼で使用する。ベースライン承認後の正式な変更要求書（CR-xx）を作成する。現
  行仕様（変更前）vs. 変更案（変更後）の差分比較、6層業務・技術影響分析（業務・法令ルール、B
  RD/SRSスコープ、UI/RBAC、DB ERD・データ移行、API・外部連携、UAT回帰・工
  数/スケジュール）、影響成果物の版数更新一覧、および変更管理委員会（CCB）決裁欄を含み、scr
  ipts/validate_cr_impact.py で検証する。
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: "1.1.0"
  category: change-governance
  sdlc_phase: phase-7-change-governance
---

# 変更要求（CR-xx）・6 層フルスタック影響分析スペシャリスト

## 目的と適用コンテキスト
`v1.0` ベースライン承認後に発生する仕様変更要望に対し、口頭での無統制な仕様追加を徹底防止します。現行仕様（Before）と変更案（After）を対比し、**6 層の業務・技術影響**、版数更新対象、追加人日工数・スケジュール影響を定量評価して変更管理委員会（CCB）の公式判断へ繋ぎます。

### 同梱リソース（5 コンポーネント構成）
- **変更要求書テンプレート：** [templates/change-request-template.md](./templates/change-request-template.md)
- **6 層影響分析規範：** [references/cr-6-layer-impact-rules.md](./references/cr-6-layer-impact-rules.md)
- **実例（eKYC 変更要求）：** [references/worked-example-ekyc-cr.md](./references/worked-example-ekyc-cr.md)
- **6 層評価静的設定：** [assets/cr-impact-layers-config.json](./assets/cr-impact-layers-config.json)
- **決定論的検証スクリプト：** [scripts/validate_cr_impact.py](./scripts/validate_cr_impact.py)

### 使用しないケース（ネガティブルーティング）
- **初版 `v1.0` のスコープ策定や BRD 新規作成** → `ba-stakeholder-scope` / `ba-brd-writer` を使用。

## ワークフロー

1. **変更前（現行仕様）vs. 変更後（変更案）の明確化：** `CR-xx` を採番し、対象ベースライン条項と差分を厳密記載します。
2. **6 層フルスタック影響分析の実施（全層必須）：** [references/cr-6-layer-impact-rules.md](./references/cr-6-layer-impact-rules.md) に従い、影響なしの場合も「評価済・影響なし」と明記します：
   - Layer 1：業務・コンプライアンスルール（`BR-xx`）
   - Layer 2：BRD / SRS スコープ・機能要件（`FR-xx` / `SYS-xx`）
   - Layer 3：画面 UI・RBAC 権限（`SCR-xx` / SoD）
   - Layer 4：データベース ERD・既存データ移行／バックフィル
   - Layer 5：API・Webhook・外部パートナー連携
   - Layer 6：QA/UAT 回帰テスト（`TC-xx`）・人日工数・リリース日程
3. **影響成果物の版数更新リスト（`v1.0 -> v1.1`）と CCB 決裁欄（承認／保留／却下）：** [references/worked-example-ekyc-cr.md](./references/worked-example-ekyc-cr.md) を参照。
4. **決定論的スクリプト検証：**
   ```bash
   python3 ./scripts/validate_cr_impact.py <path/to/cr-01.md>
   ```

## Anti-Patterns・禁止事項
- **DB 移行・外部パートナー連携・UAT 回帰工数のいずれかを飛ばして影響分析しない。**
- **CCB の書面承認なしに凍結済みベースライン文書を直接改変しない。**
- **影響ドキュメントの版数更新マッピング（`v1.0 -> v1.1`）を省略しない。**

## 期待される成果物
1. [scripts/validate_cr_impact.py](./scripts/validate_cr_impact.py) 検証済みの変更要求・6 層影響分析書。
2. **次工程ハンドオフ：** CCB 承認後、対象ベースラインを版数更新し `ba-spec-reviewer` で再監査。
