---
name: ba-compliance-privacy-spec
description: >-
  プライバシー保護、DPIA（データ保護影響評価）、個人情報台帳（PII-xx）、GDPR/APP
  I/PDPA/PCI-DSS コンプライアンス仕様を作成する際に使用してください。エンタープライ
  ズ向けプライバシー保護、データ保護影響評価（DPIA）、規制コンプライアンス仕様を作成します。個
  人情報台帳（PII-xx）、法的根拠・同意マトリクス（個人情報保護法
  APPI、GDPR、PDPA、ベトナム政令 13
  号、PIPL）、保存期間と削除権（DSAR）SLA、越境移転管理、PCI-DSS / ISO
  27001 マッピングを網羅します。RBAC 権限表（ba-rbac-audit-spec）やE
  RD（ba-erd-data-model）には使用しないでください。
license: MIT
compatibility: Designed for AI coding agents supporting the agentskills.io 5-component specification
metadata:
  author: itba-agent-skills
  version: "1.1.0"
  language: ja
  category: business-analysis
---

# プライバシー保護・DPIA・規制コンプライアンス仕様（`PII-xx`）

## このスキルを使用しないケース
- ロール権限マトリクスおよび四眼チェック SoD -> `ba-rbac-audit-spec` を使用。
- データベース論理・物理スキーマ -> `ba-erd-data-model` を使用。
- 一般プロジェクトリスク登録簿 -> `ba-risk-analysis` を使用。

## 入力ディスカバリーゲート
(1) 対象法域（個人情報保護法 APPI、GDPR、PDPA、ベトナム政令 13 号、PIPL、PCI-DSS）、(2) 通常個人情報と要配慮個人情報、(3) 越境クラウド・委託先、(4) 法定保存期間を確認します。未確定法務要件は `[要確認]` と記載します。

## 実行ワークフロー
1. **個人情報台帳（`PII-xx`）作成：** [references/privacy-dpia-frameworks-guide.md](./references/privacy-dpia-frameworks-guide.md) と [assets/privacy-frameworks-config.json](./assets/privacy-frameworks-config.json) に従い分類します。
2. **法的根拠・同意マトリクス定義：** [templates/privacy-compliance-template.md](./templates/privacy-compliance-template.md) で契約履行必須処理とマーケティング個別同意（撤回可能）を分離します。
3. **保存期間・DSAR 削除 SLA・DPIA 対策：** 匿名化／暗号鍵破棄による削除権対応と越境保護措置を明記します（[references/worked-example-fintech-dpia.md](./references/worked-example-fintech-dpia.md) 参照）。
4. **決定論的検証ゲート：**
   ```bash
   python3 ./scripts/validate_privacy_compliance.py <path/to/privacy-compliance.md>
   ```

## Anti-Patterns・禁止事項
- **マーケティング同意を利用規約へ一括抱き合わせしない：** 個別オプトイン・日時記録・撤回導線が必須です。
- **法定保存義務のある会計・監査テーブルを物理 `DELETE` しない：** 匿名化・暗号鍵破棄で両立します。
- **DSAR 応答 SLA を省略しない。**
- **法定保存年数を推測で書かない：** 法務未確認は `[要確認]`。

## 期待される成果物
1. [scripts/validate_privacy_compliance.py](./scripts/validate_privacy_compliance.py) 検証済みのプライバシー・DPIA 仕様書（`PII-xx`）。
