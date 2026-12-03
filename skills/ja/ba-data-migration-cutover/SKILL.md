---
name: ba-data-migration-cutover
description: >-
  移行範囲（稼働データ vs. アーカイブ）、移行元-移行先データマッピング仕様（DMS / MAP-xx）、
  データクレンジング＆隔離ルール（CLN-xx）、ETL 前後の件数および財務残高ゼロ差異突合（0.00 差異）、
  分単位の本番カットオーバー・切り戻し手順書（データ凍結、Go/No-Go 移行判定、引き返し不能点 PoNR、
  RBK-xx 切り戻し手順）を網羅したデータ移行・カットオーバー計画書を作成する。
  「データ移行計画」「データマッピング仕様」「カットオーバー手順」「ETL 突合」「本番切り戻し計画」「migration plan」の依頼で使用する。
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: \"1.1.0\"
  category: data-migration
  sdlc_phase: phase-5-data-cutover
---

# データ移行（DMS）・本番カットオーバー＆切り戻しスペシャリスト

## 目的と適用コンテキスト
レガシー基幹・ERP・勘定系システムの刷新プロジェクトにおいて、**残高差異 0.00 の完全突合** と **時間制約付きの確実な切り戻し（ロールバック）** を担保するエンタープライズ移行・カットオーバー手順書を作成します。

### 同梱リソース（5 コンポーネント構成）
- **移行・カットオーバーテンプレート：** [templates/migration-cutover-template.md](./templates/migration-cutover-template.md)
- **突合ゲート・カットオーバー規範：** [references/migration-reconciliation-cutover.md](./references/migration-reconciliation-cutover.md)
- **実例（勘定系口座データ移行）：** [references/worked-example-account-migration.md](./references/worked-example-account-migration.md)
- **突合ゲート設定：** [assets/reconciliation-gates-config.json](./assets/reconciliation-gates-config.json)
- **決定論的検証スクリプト：** [scripts/validate_migration_plan.py](./scripts/validate_migration_plan.py)

### 使用しないケース（ネガティブルーティング）
- **通常運用の BI レポート仕様書** → `ba-sql-analytics-report` を使用。
- **オンライン REST API 項目マッピング** → `ba-api-integration-spec` を使用。

## ワークフロー

1. **データ移行範囲と方針の確定：** 稼働中データ（新 DB 移行対象）と履歴アーカイブ（参照専用保管）を明確分離します。
2. **データマッピング仕様（`MAP-xx`）＆クレンジング・隔離ルール（`CLN-xx`）：** 変換規則・デフォルト値・異常データの隔離テーブル（Quarantine）退避手順を定義します。
3. **ETL 前後ゼロ差異突合ゲート（`REC-xx`）：** **レコード件数（`COUNT`）** と **財務残高合計（`SUM` 差異 `= 0.00`）** の両方を必須ゲートとして設定します。
4. **分単位カットオーバー＆切り戻し手順書（`CUT-xx` / `RBK-xx`）：** **データ凍結（Data Freeze / READ ONLY）**、**Go/No-Go 移行判定**、**引き返し不能点（Point of No Return / PoNR）**、および PoNR 前に発動する **切り戻し手順（`RBK-xx`）** を明記します（[references/migration-reconciliation-cutover.md](./references/migration-reconciliation-cutover.md) および [references/worked-example-account-migration.md](./references/worked-example-account-migration.md) 参照）。
5. **決定論的スクリプト検証：**
   ```bash
   python3 ./scripts/validate_migration_plan.py <path/to/migration-plan.md>
   ```

## Anti-Patterns・禁止事項
- **件数（`COUNT`）だけ突合して金額合計（`SUM` 差異 `0.00`）の検証を省かない。**
- **データ凍結（Data Freeze）や切り戻し手順（Rollback）のない移行計画を承認しない。**
- **変換エラーとなった不正データを無言で破棄しない：** 必ず隔離テーブル（Quarantine）へ退避し業務確認を得る。

## 期待される成果物
1. [scripts/validate_migration_plan.py](./scripts/validate_migration_plan.py) 検証済みのデータ移行・カットオーバー計画書。
2. **次工程ハンドオフ：** `ba-uat-test-suite` へ連携し、本番リハーサル（Dress Rehearsal）の受入検証を実施。
