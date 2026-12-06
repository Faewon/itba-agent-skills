---
name: ba-uat-test-suite
description: >-
  「UAT テストケース」「受入テスト計画」「テストシナリオ」「RTM トレーサビリティ」「UAT
  サインオフ」「UAT test
  cases」の依頼で使用する。エンタープライズ受入テスト（UAT）計画、6カテゴリ UAT
  テストケース（TC-xx：正常系、代替系、異常系、境界値分析 BVA、RBAC/SoD
  権限、同時実行・冪等性）、テストデータマトリクス、双方向要件トレーサビリティマトリクス（OBJ
  -> BR -> FR -> UC/US -> TC）、および UAT
  受入承認サインオフ一式を作成し、scripts/validate_uat_coverage.py
  で検証する。
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: "1.1.0"
  category: quality-governance
  sdlc_phase: phase-6-qa-governance
---

# 受入テスト（UAT）テストスイート・RTM 網羅スペシャリスト

## 目的と適用コンテキスト
リリース前に全ビジネス要件を `100%` 業務検証できるよう、**開始条件／終了条件（Entry & Exit Criteria）**、**6 カテゴリ網羅テストケース（`TC-xx`）**、**双方向 RTM**、および **検収サインオフ書** を一括策定します。

### 同梱リソース（5 コンポーネント構成）
- **UAT テストスイートテンプレート：** [templates/uat-test-suite-template.md](./templates/uat-test-suite-template.md)
- **BVA 境界値・RTM 規範：** [references/uat-bva-rtm-rules.md](./references/uat-bva-rtm-rules.md)
- **実例（eKYC UAT テストスイート）：** [references/worked-example-ekyc-uat.md](./references/worked-example-ekyc-uat.md)
- **6 カテゴリ設定：** [assets/uat-6-categories-config.json](./assets/uat-6-categories-config.json)
- **決定論的網羅検証スクリプト：** [scripts/validate_uat_coverage.py](./scripts/validate_uat_coverage.py)

### 使用しないケース（ネガティブルーティング）
- **開発者向け単体テストコード執筆** → UAT は業務受入シナリオ対象。
- **仕様書の静的品質レビュー** → 先に `ba-spec-reviewer` を実行。

## ワークフロー

1. **UAT 開始条件（Entry Criteria）と終了条件（Exit Criteria）の定義。**
2. **6 カテゴリ UAT テストケースの設計（`TC-01..`）：** 正常系（Happy Path）、代替系、異常系（Negative）、境界値分析（BVA）、RBAC/四眼 SoD 権限検証、同時実行／冪等再送テストを網羅します（[references/uat-bva-rtm-rules.md](./references/uat-bva-rtm-rules.md) および [references/worked-example-ekyc-uat.md](./references/worked-example-ekyc-uat.md) 参照）。
3. **100% `FR-xx -> TC-xx` RTM 紐付けと受入承認サインオフ欄の作成。**
4. **決定論的網羅検証：**
   ```bash
   python3 ./scripts/validate_uat_coverage.py <path/to/uat-suite.md> [path/to/brd.md]
   ```

## Anti-Patterns・禁止事項
- **正常系（Happy Path）のみ作成して異常系・境界値（BVA）・権限・冪等テストを省かない。**
- **どの `TC-xx` とも紐付かない未テストの `FR-xx` を残さない。**
- **開始／終了条件および正式な受入承認（サインオフ）欄を省略しない。**

## 期待される成果物
1. [scripts/validate_uat_coverage.py](./scripts/validate_uat_coverage.py) 検証済みの UAT テストスイート・RTM・サインオフ一式。
2. **次工程ハンドオフ：** 受入承認後に `v1.0` を凍結し、以降の仕様変更は `ba-change-request-impact` で統制。
