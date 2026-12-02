# ITBA メソドロジー・5 コンポーネント標準・6 品質ゲート

本ドキュメントは `itba-agent-skills` に含まれる **31 の BABOK® v3 ＋ モダンエンタープライズ多言語スキル（EN / VI / ZH / JA 計 124 個の自己完結型 5 コンポーネントパッケージ）** に共通する設計基準を定義し、戦略分析・企画・要件定義・モデリング・基本設計・データ移行・UAT・変更管理・リリース後評価の全工程で **双方向トレーサビリティ（RTM）** と決定論的監査を実現します。

---

## 1. 自己完結型 5 コンポーネントスキル標準（5-Component Standard）

`skills/{en,vi,zh,ja}/<skill-name>/` 配下の全スキルは以下 5 コンポーネントを完備し、リポジトリ内でも `~/.claude/skills/`・`~/.cursor/skills/`・`~/.gemini/config/skills/` へ単体インストールした場合でも同一動作します：

1. **`SKILL.md`（`<= 500` 行）：** `agentskills.io` YAML フロントマター（`name`, `description`, `license`, `compatibility`, `metadata`）＋ネガティブルーティング＋入力ディスカバリーゲート＋ワークフロー＋Anti-Patterns。
2. **`scripts/`：** 外部依存ゼロの Python 3 検証スクリプト（`--help` 対応、終了コード `0`/`1`）。
3. **`references/`（1 階層）：** ドメイン規範、監査ルーブリック、実例ガイド。
4. **`assets/`：** JSON スキーマ、正規表現・スタイル設定、業務ルール定義ファイル。
5. **`templates/`：** 各種出力テンプレート（`.md`, `.drawio`, `.puml`, `.yaml`, `.sql`, `.html`）。

---

## 2. 標準 ID 採番規則（エンドツーエンド RTM）

| プレフィックス | 対象成果物・要素 | 例 | 主担当スキル |
| :---: | :--- | :---: | :--- |
| `Q-xx` | 役割別オープン質問 | `Q-01` | `ba-elicitation-plan` |
| `DEC-xx` | 会議決定事項 | `DEC-01` | `ba-meeting-minutes` |
| `OQ-xx` | 未決事項・オープン課題 | `OQ-01` | 全スキル |
| `GAP-xx` | As-Is / To-Be ギャップ | `GAP-01` | `ba-gap-ooa` |
| `OBJ-xx` | ビジネス目標 | `OBJ-01` | `ba-brd-writer` |
| `BR-xx` | 業務・コンプライアンスルール | `BR-01` | `ba-brd-writer` |
| `FR-xx` | 機能要件（MoSCoW） | `FR-01` | `ba-brd-writer` |
| `NFR-xx` | 定量非機能要件 | `NFR-01` | `ba-brd-writer` |
| `SYS-xx` | システム機能仕様 | `SYS-01` | `ba-srs-writer` |
| `CRON-xx` | バッチ・定期ジョブ | `CRON-01` | `ba-srs-writer` |
| `UC-xx` | 13 項目ユースケース仕様 | `UC-01` | `ba-usecase-spec` |
| `US-xx` | アジャイル・ユーザーストーリー | `US-01` | `ba-user-story` |
| `SCR-xx` | 画面 UI 仕様 | `SCR-01` | `ba-screen-ui-spec` |
| `EVT-xx` | マルチチャネル通知イベント | `EVT-01` | `ba-rbac-audit-spec` |
| `API-xx` | REST / Webhook API 契約 | `API-01` | `ba-api-integration-spec` |
| `RPT-xx` / `KPI-xx` | レポート・KPI 計算式 | `RPT-01` | `ba-sql-analytics-report` |
| `TC-xx` | UAT テストケース | `TC-01` | `ba-uat-test-suite` |
| `CR-xx` | ベースライン後変更要求 | `CR-01` | `ba-change-request-impact` |
| `REV-xx` | 仕様書監査ルール | `REV-01` | `ba-spec-reviewer` |

---

## 3. ライフサイクル 6 品質ゲート（Quality Gates）

1. **Gate 1（企画・ヒアリング）：** 10 列ステークホルダー登録簿の戦略担当はデリバリー側ロール限定。未決課題は `OQ-xx` へ分離し `DEC-xx` に混入させない。
2. **Gate 2（業務分析・BPMN）：** `FR-xx` を顧客アプリ／運用管理画面へ分離し `Must <= 70%`、`NFR-xx` 定量化、OOA のアクター／オブジェクト分離、BPMN `.drawio` XML 検証合格。
3. **Gate 3（機能・振る舞い仕様）：** SRS の `FR -> SYS` 紐付けと `CRON-xx` 耐障害定義、状態遷移図の行き止まりゼロ、ユースケースのトリガー／事前条件分離。
4. **Gate 4（基本設計）：** 画面仕様の 5 UI 状態＋項目検証マトリクス、RBAC 四眼チェック（`Maker != Checker`）、3NF ERD＋`DECIMAL(19,4)` 金額型、API シーケンスの `Idempotency-Key` とタイムアウト待避。
5. **Gate 5（データ・移行・BI）：** 安全な突合 SQL（無制限 `SELECT *`・浮動小数点集計禁止）とカットオフ定義、データ移行の `0.00` 残高差異ゲートおよび切り戻し手順完備。
6. **Gate 6（監査・UAT・変更統制）：** `audit_spec_traceability.py --require-tc` で `100% FR -> UC/US -> TC` 網羅と未解決 `[要確認]` 0 件を確認し、承認後変更は `CR-xx` 6 層影響分析を必須化。

---

## 4. ハルシネーション防止ルール
- 事実情報（氏名、期日、閾値、SLA、計算式）が未提供の場合は捏造せず、必ず **`[要確認]`** と明記する。

---

## 5. BABOK® Guide v3 完全準拠（100% カバレッジ）
- **BACCM™ 6 つの中核概念：** Change、Need、Solution、Stakeholder、Value、Context。
- **4 層要求分類スキーマ：** ビジネス要求（`OBJ-xx`）、ステークホルダー要求（`STK-xx`）、ソリューション要求（`FR-xx` / `NFR-xx`）、移行要求（`TRN-xx`）。
- **7.2 検証（Verification）対 7.3 妥当性確認（Validation）：** 検証は 9 つの要求品質特性をチェックし、妥当性確認はビジネス価値との整合性を確認します。
- **全 30 タスク・29 コンピテンシー・50 テクニック・5 パースペクティブ対応表：** [BABOK-V3-COVERAGE-MATRIX.md](../en/BABOK-V3-COVERAGE-MATRIX.md) を参照してください。
