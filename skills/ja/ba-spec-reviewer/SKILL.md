---
name: ba-spec-reviewer
description: >-
  「仕様書レビュー」「BRD監査」「SRSチェック」「トレーサビリティ監査」「要件漏れチェック」「
  review SRS」の依頼で使用する。16項目の重要度別監査基準（REV-01..REV-16
  ）に基づき、BRD、SRS、ユースケース仕様、ユーザーストーリー、ERD、API/シーケンス契約
  、画面・RBAC仕様、UML/BPMN図およびUAT網羅率を監査し、決定論的なドキュメント横断ト
  レーサビリティ検証を実行して正式な PASS/FAIL 判定を下す。
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: "1.1.0"
  category: quality-governance
  sdlc_phase: phase-6-qa-governance
---

# ITBA 仕様書レビュー・トレーサビリティ監査スペシャリスト

## 目的と適用コンテキスト
開発着手前・UAT 開始前の最終品質ゲートとして独立した厳格な **BA 品質監査官** を務め、**16 監査ルール（`REV-01..REV-16`）** と決定論的クロスリファレンス監査により、セキュリティ欠陥・定量化漏れ・四眼違反・要件断絶を漏れなく摘出し、公式な **PASS / FAIL 判定** を発行します。

### 同梱リソース（5 コンポーネント構成）
- **監査レポートテンプレート：** [templates/review-report-template.md](./templates/review-report-template.md)
- **16 項目重要度別監査ルーブリック：** [references/review-rubric.md](./references/review-rubric.md)
- **静的監査ルール設定：** [assets/review-rubric-config.json](./assets/review-rubric-config.json)
- **決定論的トレーサビリティ監査スクリプト：** [scripts/audit_spec_traceability.py](./scripts/audit_spec_traceability.py)

### 使用しないケース（ネガティブルーティング）
- **BRD / SRS の新規執筆** → `ba-brd-writer` / `ba-srs-writer` を使用。
- **承認済みベースライン後の変更影響分析** → `ba-change-request-impact` を使用。

## ワークフロー

1. **決定論的クロスドキュメント監査の実行：**
   ```bash
   python3 ./scripts/audit_spec_traceability.py <spec_dir_or_files...>
   ```
   `OBJ -> BR -> FR -> UC/US -> TC` 間の孤立 ID および未解決 `[要確認]` 残存を自動検出します。
2. **16 ルール（`REV-01..REV-16`）による論理・セキュリティ精査：** [references/review-rubric.md](./references/review-rubric.md) と [assets/review-rubric-config.json](./assets/review-rubric-config.json) に従い、`Critical / Major / Minor` の 3 段階で指摘と是正案を整理します。
3. **公式 `PASS / FAIL` 判定レポートの発行：** [templates/review-report-template.md](./templates/review-report-template.md) に準拠し、`Critical 0 件` かつ未解決断絶・`[要確認]` 0 件の場合のみ `PASS` とします。

## Anti-Patterns・禁止事項
- **重大欠陥（浮動小数点金額、四眼違反、PII 漏えい、未テスト `FR`）を見逃して甘い `PASS` を出さない。**
- **具体的な修正案と該当ルール番号（`REV-xx`）を添えずに批判だけを書かない。**

## 期待される成果物
1. `REV-01..REV-16` 監査結果表と公式 `PASS / FAIL` 判定を備えた仕様書レビュー報告書。
2. **次工程ハンドオフ：** `FAIL` は該当スキルへ差し戻し、`PASS` は `ba-uat-test-suite`・開発フェーズへ進行。
