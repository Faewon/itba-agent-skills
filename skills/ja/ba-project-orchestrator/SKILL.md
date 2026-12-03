---
name: ba-project-orchestrator
description: >-
  ビジネス構想から全6段階のSDLC品質ゲートにわたりITBAプロジェクト全体をエンドツーエンドで
  オーケストレーションし、最適なデリバリートラック（新規開発 Track A、レガシー基幹移行 Track B、
  ベースライン後の変更要求 Track C）を選定、各専門BAスキルを順次連携させ、
  scripts/validate_master_tracker.py で検証される ba-spec/MASTER.md 進捗台帳を維持管理する。
  「BAワークフロー全体を実行」「BAプロジェクトを統括」「BAオートパイロット開始」
  「要件定義〜UATまで一気通貫で計画」「MASTER.md を管理」などの依頼で使用する。
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: \"1.1.0\"
  category: orchestration
  sdlc_phase: end-to-end-lifecycle
---

# BA プロジェクト総括オーケストレーター（6 ゲート自動統括）

## 目的と適用コンテキスト
ユーザーから初期のビジネス要件や企画概要を受け取り、どの専門スキルを次に呼ぶべきかを都度迷うことなく **要件定義から基本設計・UAT・変更管理まで一気通貫** で遂行する **リード ITBA コーディネーター** として機能します。唯一の進捗台帳（`ba-spec/MASTER.md`）を初期化・更新し、**6 段階の品質ゲート（Quality Gates）** を厳格に運用して上流工程の飛ばしを防ぎ、[scripts/validate_master_tracker.py](./scripts/validate_master_tracker.py) によりゲート通過条件を決定論的に検証します。

### 使用しないケース（ネガティブルーティング）
- **単一の成果物のみを求められた場合**（例：「ERD だけ描いて」→ `ba-erd-data-model`、「要件定義書 BRD だけ作成して」→ `ba-brd-writer`、「UAT テストケースだけ作成して」→ `ba-uat-test-suite`）は、該当する専門スキルを直接呼び出してください。

## 入力ディスカバリーゲート
`ba-spec/MASTER.md` を初期化する前に以下を確認します：
1. **プロジェクトトラック種別：** `Track A（新規プロダクト・機能開発）`、`Track B（レガシー基幹移行・カットオーバー）`、`Track C（ベースライン承認後の変更要求 CR）`。
2. **対象ドメインと規制要件：** 金融・フィンテック、SaaS、医療、EC などの法規制・リリース期限。
3. **既存成果物の有無：** 議事録、ステークホルダー一覧、承認済み BRD などが既にあれば該当ゲートを `DONE` として反映。

スケジュールや責任者が未確定であっても、[templates/master-tracker-template.md](./templates/master-tracker-template.md) から台帳を生成し、未確定項目には `[要確認]` を明示します。

## ワークフロー

1. **トラック選定と `ba-spec/MASTER.md` の初期化：**
   - [assets/orchestration-gates-config.json](./assets/orchestration-gates-config.json) および [references/orchestration-6-gates.md](./references/orchestration-6-gates.md) から 6 ゲート標準ルーティングを読み込みます。
   - [templates/master-tracker-template.md](./templates/master-tracker-template.md) に基づき、成果物パス・担当スキル・ゲート終了条件を記載した `ba-spec/MASTER.md` を生成します。

2. **6 品質ゲートに沿った専門スキルの順次実行：**
   - **ゲート 1（Gate 1）— 企画・スコープ・ヒアリング：** `ba-stakeholder-scope` → `ba-elicitation-plan` → `ba-meeting-minutes`
   - **ゲート 2（Gate 2）— 業務分析・プロセス設計：** `ba-gap-ooa` → `ba-bpmn-architect` → `ba-brd-writer`
   - **ゲート 3（Gate 3）— 機能仕様・振る舞い設計：** `ba-srs-writer` → `ba-usecase-spec` → `ba-uml-state-activity` → `ba-user-story`
   - **ゲート 4（Gate 4）— 画面・権限・データ・API 基本設計：** `ba-screen-ui-spec` → `ba-wireframe-prototype` → `ba-rbac-audit-spec` → `ba-erd-data-model` → `ba-api-integration-spec`
   - **ゲート 5（Gate 5）— SQL 照合・データ移行・カットオーバー：** `ba-sql-analytics-report` → `ba-data-migration-cutover`
   - **ゲート 6（Gate 6）— 品質監査・UAT・変更統制：** `ba-spec-reviewer` → `ba-uat-test-suite` → `ba-change-request-impact`
   - *狙い：* 上流 ID（`OBJ -> BR -> FR -> SYS -> UC/US -> SCR/API -> TC`）をゲート間で引き継ぐことで、孤立要件ゼロの `100%` 双方向 RTM トレーサビリティを担保します。
   - 実例は [references/worked-example-master-tracker.md](./references/worked-example-master-tracker.md) を参照してください。

3. **ゲート通過監査と Office 出力：**
   - 上流成果物が `BLOCKED` または検証スクリプト不合格のまま次ゲートへ進むことは厳禁です。
   - Gate 6 通過後、必要に応じて `scripts/export_office.py` で Word（`.docx`）および Excel（`.xlsx`）納品パッケージを出力します。

4. **決定論的スクリプト検証：**
   ```bash
   python3 ./scripts/validate_master_tracker.py <path-to-MASTER.md>
   ```

- **静的設定・スキーマ（`assets/`）：** [orchestration-gates-config.json](./assets/orchestration-gates-config.json) — 新規開発・移行・変更管理 3 トラックの 6 ゲートマトリクス。

## Anti-Patterns・禁止事項
- **上流ゲートを飛ばして設計に入らない：** `OBJ/BR/FR` の合意なしに ERD や API 仕様を作成してはなりません。
- **未完了ゲートや `[要確認]` を残したまま `READY_FOR_DEV` / `SIGN_OFF` にしない：** Gate 1〜4 が `PENDING`/`BLOCKED`、または `[要確認]` が 1 件でも残存する場合は移行不可です。
- **トラック要件を省略しない：** 基幹移行案件で `ba-data-migration-cutover` や照合 SQL を省略してはなりません。
- **未確認の期日や担当者を捏造しない：** 必ず `[要確認]` として明記します。

## 期待される成果物
1. [scripts/validate_master_tracker.py](./scripts/validate_master_tracker.py) で合格した `ba-spec/MASTER.md`。
2. 現在のゲート状況、残存 `[要確認]` リスト、および次に実行すべき専門スキルの案内。
