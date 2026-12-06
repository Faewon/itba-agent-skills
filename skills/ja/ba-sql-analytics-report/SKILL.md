---
name: ba-sql-analytics-report
description: >-
  「突合 SQL」「照合クエリ」「データ調査 SQL」「レポート仕様書」「BI
  ダッシュボード仕様」「KPI 定義」の依頼で使用する。本番環境でも安全な BA 診断・突合
  SQL クエリ（孤立レコード検出、ROW_NUMBER
  重複検出、Null/滞留ステータス調査、DECIMAL
  固定小数点による元帳対取引残高照合）を作成し、トレーサブルな BI・業務レポート／KPI
  仕様書（RPT-xx、KPI-xx：厳密な分子/分母計算式、T+0/T+1
  締め処理カットオフ、タイムゾーン、HALF_UP 丸め、RBAC
  マスキング、出力上限）を定義する。
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: "1.1.0"
  category: data-analytics
  sdlc_phase: phase-5-data-cutover
---

# BA 本番安全 SQL 照合・BI レポート仕様スペシャリスト

## 目的と適用コンテキスト
参照レプリカ上で安全に実行できる **読み取り専用データ診断・会計突合 SQL** と、計算式・締め時刻（Cut-off）・タイムゾーン・丸め規則・権限制御を厳密定義した **BI／業務レポート仕様書（`RPT-xx` / `KPI-xx`）** を提供します。

### 同梱リソース（5 コンポーネント構成）
- **診断・突合 SQL テンプレート：** [templates/diagnostic-queries-template.sql](./templates/diagnostic-queries-template.sql)
- **レポート仕様テンプレート：** [templates/report-spec-template.md](./templates/report-spec-template.md)
- **BA SQL 安全・BI 規範：** [references/ba-sql-and-bi-rules.md](./references/ba-sql-and-bi-rules.md)
- **実例（日次残高突合レポート）：** [references/worked-example-reconciliation-report.md](./references/worked-example-reconciliation-report.md)
- **KPI 締め・丸め設定：** [assets/kpi-cutoff-rounding-config.json](./assets/kpi-cutoff-rounding-config.json)
- **決定論的 SQL・レポート検証スクリプト：** [scripts/validate_sql_and_report.py](./scripts/validate_sql_and_report.py)

### 使用しないケース（ネガティブルーティング）
- **新規テーブルの 3NF ERD 設計** → `ba-erd-data-model` を使用。
- **本番停止を伴う一括データ移行・切り戻し手順** → `ba-data-migration-cutover` を使用。

## ワークフロー

1. **本番安全な診断・突合 SQL の作成（`.sql`）：** 読み取り専用 `SELECT/WITH` のみ、`LIMIT` なし `SELECT *` 禁止、全 `JOIN` に `ON/USING` 必須、金額は `DECIMAL(18,2)` キャスト、1:N ファンアウト防止のため CTE で事前集約します。
2. **BI・業務レポート仕様書の作成（`RPT-xx` / `KPI-xx`）：** [templates/report-spec-template.md](./templates/report-spec-template.md) と [references/ba-sql-and-bi-rules.md](./references/ba-sql-and-bi-rules.md) に沿って、分子/分母計算式（`NULLIF` ゼロ除算防止）、カットオフ締め時刻（`T+0`/`T+1`）、タイムゾーン（`Asia/Tokyo`/`JST`）、丸め規則および出力制限を明記します（[references/worked-example-reconciliation-report.md](./references/worked-example-reconciliation-report.md) 参照）。
3. **決定論的スクリプト検証：**
   ```bash
   python3 ./scripts/validate_sql_and_report.py <path/to/queries.sql> <path/to/report-spec.md>
   ```

## Anti-Patterns・禁止事項
- **更新・削除 SQL（`DROP`/`TRUNCATE`/`DELETE`/`UPDATE`）や `LIMIT` なしの `SELECT *` を書かない。**
- **金額集計に `FLOAT`/`DOUBLE` を使わない、またゼロ除算対策 `NULLIF` を省略しない。**
- **レポート仕様から締め時刻（Cut-off）やタイムゾーン定義を省かない。**

## 期待される成果物
1. [scripts/validate_sql_and_report.py](./scripts/validate_sql_and_report.py) 検証済みの `.sql` 照合クエリおよび `.md` レポート仕様書。
2. **次工程ハンドオフ：** 移行案件では `ba-data-migration-cutover` の ETL 後突合ゲートとして連携。
