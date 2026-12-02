# 6 ゲート ITBA デリバリートラックと通過条件

## 1. デリバリートラックの選定基準

| トラック（Track） | 選定シーン | 必須スキル実行順 |
| :--- | :--- | :--- |
| **Track A — 新規開発（Greenfield）** | デジタルバンキング、SaaS モジュール、予約基盤のゼロからの構築 | `ba-stakeholder-scope` → `ba-elicitation-plan` → `ba-brd-writer` → `ba-bpmn-architect` → `ba-srs-writer` → `ba-usecase-spec` → `ba-uml-state-activity` → `ba-screen-ui-spec` → `ba-wireframe-prototype` → `ba-rbac-audit-spec` → `ba-erd-data-model` → `ba-api-integration-spec` → `ba-spec-reviewer` → `ba-uat-test-suite` |
| **Track B — 基幹データ移行（Migration）** | 既存 DB・ERP・勘定系の刷新および残高ゼロ差異移行 | `ba-stakeholder-scope` → `ba-gap-ooa` → `ba-erd-data-model` → `ba-data-migration-cutover` → `ba-sql-analytics-report` → `ba-uat-test-suite` → `ba-spec-reviewer` |
| **Track C — ベースライン後変更（CR）** | `v1.0` 承認後の仕様変更・追加要求 | `ba-change-request-impact` → 影響対象ベースラインの版数更新 → `ba-spec-reviewer` |

---

## 2. ゲート通過必須条件（Exit Criteria）
- **Gate 1 通過：** 10 列ステークホルダー登録簿合格（戦略担当は開発・デリバリー側ロール限定）、顧客アプリ／運用管理画面のスコープ分離。
- **Gate 2 通過：** `BRD` に `OBJ/BR/FR/NFR`、`Must <= 70%`、定量 NFR、セキュリティ差し戻し記録が揃い、BPMN `.drawio` が XML 検証合格。
- **Gate 3 通過：** `SRS` の `FR -> SYS` 紐付けと `CRON-xx` 定義、状態遷移図の検証合格、`Must` 要件の `100%` カバー。
- **Gate 4 通過：** 5 状態 UI 仕様（＋任意 HTML ワイヤーフレーム）、RBAC の四眼チェック（SoD）違反 0 件、ERD・API シーケンス検証合格。
- **Gate 5 通過：** 照合 SQL リント合格、移行計画の `0.00` 金額差異チェックと切り戻し手順完備。
- **Gate 6 通過：** `ba-spec-reviewer` が `PASS`（Critical 0 件）、UAT の `FR -> TC` 100% 網羅、未解決 `[要確認]` 0 件。
