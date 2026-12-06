<div align="center">

<img src="assets/banner.png" alt="ITBA Agent Skills Banner" width="100%"/>

# ITBA Agent Skills

**IT ビジネスアナリスト（ITBA）・システムアナリスト（SA）向け BABOK® v3 ＋ モダンエンタープライズ 31 スキル × 4 言語（EN / VI / 简体中文 / 日本語 — 124 パッケージ）5 コンポーネント Agent Skills スイート・ローカル MCP サーバー・Jira/RTM/HTML/Word/Excel エクスポーター**

*初期の企画概要から、戦略分析・ビジネスケース、双方向トレーサブルな要件定義書（BRD）、ISO/IEC/IEEE 29148 SRS、BPMN 2.0 Draw.io XML、3NF クロウズフット ERD、OpenAPI・シーケンス契約、オフライン対話型 HTML ワイヤーフレーム、RBAC/四眼チェック権限マトリクス、本番安全突合 SQL、UAT テストスイート、リリース後ソリューション評価、Word/Excel 納品資料までを 6 つの AI 開発プラットフォーム上で一貫生成します。*

<br/>

<p align="center">
  <a href="https://agentskills.io"><img src="https://img.shields.io/badge/Standard-agentskills.io%20(5--Component)-0284C7.svg?style=for-the-badge" alt="agentskills.io Standard"/></a>
  <a href="#スキルカタログ31-スキル--4-言語--124-パッケージ"><img src="https://img.shields.io/badge/Skills-31%20x%204%20Langs%20(124%20Packages)-059669.svg?style=for-the-badge" alt="31 Multilingual Skills"/></a>
  <a href="#オフライン知識エンジンブループリント生成"><img src="https://img.shields.io/badge/BABOK_v3_KB-286%20Rules%20(16%20Domains)-111827.svg?style=for-the-badge" alt="286 Structured Rules"/></a>
  <a href="mcp/README.md"><img src="https://img.shields.io/badge/MCP_Server-8%20Tools%20%2B%204%20Prompts-7C3AED.svg?style=for-the-badge" alt="Local MCP Server"/></a>
  <a href="https://faewon.github.io/itba-agent-skills/"><img src="https://img.shields.io/badge/Live_Catalog-GitHub%20Pages-0284C7.svg?style=for-the-badge" alt="Live Interactive Catalog"/></a>
  <a href=".github/workflows/skills-checks.yml"><img src="https://img.shields.io/badge/CI-GitHub%20Actions-475569.svg?style=for-the-badge&logo=githubactions&logoColor=white" alt="GitHub Actions CI"/></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-059669.svg?style=for-the-badge" alt="MIT License"/></a>
</p>

[![M8ven Score](https://m8ven.ai/badge/mcp/faewon-itba-agent-skills-xvtq4g?v=e6888d72f7dfed66630088f2d1f6d03d)](https://m8ven.ai/mcp/faewon-itba-agent-skills-xvtq4g?s=readme)

**言語切替：** [English](README.md) | [Tiếng Việt](README.vi.md) | [简体中文](README.zh.md) | **日本語**

[ブループリント](#オフライン知識エンジンブループリント生成) •
[5 コンポーネント構造](#標準-5-コンポーネント自己完結スキル構造) •
[スキル一覧 (31)](#スキルカタログ31-スキル--4-言語--124-パッケージ) •
[BABOK v3 マトリクス](docs/en/BABOK-V3-COVERAGE-MATRIX.md) •
[Word / Excel 出力](#オフライン-word-docx--excel-xlsx-出力) •
[インストール](#マルチプラットフォーム導入) •
[検証・CI](#自動検証と-ci) •
[メソドロジー](docs/ja/METHODOLOGY.md) •
[変更履歴](CHANGELOG.md)

</div>

---

> [!IMPORTANT]
> **なぜ ITBA AGENT SKILLS が必要なのか？**
>
> 場当たり的なプロンプトではエンタープライズ要件定義・基本設計の品質を保てません。新しいチャットごとに 10 列ステークホルダー登録簿を忘れ、未確定提案を決定事項に混ぜ、「高速・安全」といった曖昧な NFR を書き、金額列に `FLOAT` を使い、作成者と承認者を同一ロールに許可して四眼原則（SoD）を破り、不明な仕様を `[要確認]` にせず捏造してしまいます。
>
> **ITBA Agent Skills v1.1** は **31 の BABOK® v3 ＋ モダンエンタープライズ自己完結型 5 コンポーネントスキル**（**English / Tiếng Việt / 简体中文 / 日本語** の 4 言語 100% 同一構成・計 **124 パッケージ**）、**9 テーブル CSV 知識ベース（16 業界・BABOK® v3 完全収録 286 ルール）**、**統合オフライン CLI（`scripts/itba.py`）**、**8 ツール＋4 ワークフロープロンプト対応ローカル MCP サーバー**、**0–100 点仕様品質スコアカード（`score_spec_suite.py`）**、および外部依存ゼロの **Word/Excel/Jira/ADO/Linear/GitHub/Confluence/Notion/RTM/HTML Portal エクスポーター** を統合しています。

---

## 標準 5 コンポーネント自己完結スキル構造

`skills/ja/<skill-name>/`（および `en/`・`vi/`・`zh/`）の全スキルは 5 コンポーネント構成を備え、どの AI プラットフォームに導入しても単体で完結動作します：

```text
<skill-name>/
├── SKILL.md            # 必須：YAML メタデータ＋ネガティブルーティング＋手順＋Anti-Patterns（<= 500 行）
├── scripts/            # 実行可能な Python 3 標準ライブラリ検証スクリプト（外部依存ゼロ、--help、終了コード 0/1）
├── references/         # 1 階層の設計規範・監査ルーブリック・実例ドキュメント
├── assets/             # 静的 JSON スキーマ・正規表現/スタイルプリセット・設定ファイル
└── templates/          # 成果物出力テンプレート（.md, .drawio, .puml, .yaml, .sql, .html）
```

---

## オフライン知識エンジン・ブループリント生成

API キー不要・Python 標準ライブラリのみでドメイン特化型の **ITBA Master Blueprint** をオフライン生成できます：

```bash
python3 scripts/ba_blueprint.py "online eKYC banking onboarding" --project "Digital Bank eKYC" --perspective it --persist ./ba-spec
```

CJK（日本語・中国語）および英越対応のオフライン BM25 検索：

```bash
python3 scripts/search.py "online eKYC banking" --domain domains --top 2
python3 scripts/search.py "decimal erd float money" --domain anti-patterns --top 3
python3 scripts/search.py "maker checker sod" --domain glossary --top 3
```

---

## スキルカタログ（31 スキル × 4 言語 = 124 パッケージ）

4 言語版（`skills/ja/`、`skills/en/`、`skills/vi/`、`skills/zh/`）は BABOK® v3 全 30 タスク・50 テクニック・29 コンピテンシー・5 パースペクティブ（[BABOK-V3-COVERAGE-MATRIX.md](docs/en/BABOK-V3-COVERAGE-MATRIX.md)）およびモダンエンタープライズ 4 スキルを網羅し、CI により **100% 5 コンポーネント同一構成** が保証されています：

| SDLC フェーズ | スキル名 | 主な成果物とガードレール | 同梱検証スクリプト（`scripts/`） | 日本語 | EN | VI | 中文 |
| :---: | :--- | :--- | :--- | :-: | :-: | :-: | :-: |
| **0. 総括統制** | **`ba-project-orchestrator`** | 全 6 ゲートを統括し新規/移行/CR トラックを選定、`ba-spec/MASTER.md` を追跡 | `validate_master_tracker.py` | [JA](skills/ja/ba-project-orchestrator/SKILL.md) | [EN](skills/en/ba-project-orchestrator/SKILL.md) | [VI](skills/vi/ba-project-orchestrator/SKILL.md) | [ZH](skills/zh/ba-project-orchestrator/SKILL.md) |
| **1. 企画聴取** | **`ba-stakeholder-scope`** | 影響度-関心度 4 象限、10 列ステークホルダー登録簿（戦略担当＝推進側限定）、チャネル分離スコープ | `validate_stakeholder_register.py` | [JA](skills/ja/ba-stakeholder-scope/SKILL.md) | [EN](skills/en/ba-stakeholder-scope/SKILL.md) | [VI](skills/vi/ba-stakeholder-scope/SKILL.md) | [ZH](skills/zh/ba-stakeholder-scope/SKILL.md) |
| **1. 企画聴取** | **`ba-elicitation-plan`** | BABOK ヒアリング計画、事前資料ギャップ分析、役割別オープン質問集（`Q-xx`） | `validate_elicitation_plan.py` | [JA](skills/ja/ba-elicitation-plan/SKILL.md) | [EN](skills/en/ba-elicitation-plan/SKILL.md) | [VI](skills/vi/ba-elicitation-plan/SKILL.md) | [ZH](skills/zh/ba-elicitation-plan/SKILL.md) |
| **1. 企画聴取** | **`ba-meeting-minutes`** | 監査可能な議事録（`DEC-xx`／`OQ-xx` 分離、実名担当＋具体期日アクション、確認メール文案） | `validate_mom.py` | [JA](skills/ja/ba-meeting-minutes/SKILL.md) | [EN](skills/en/ba-meeting-minutes/SKILL.md) | [VI](skills/vi/ba-meeting-minutes/SKILL.md) | [ZH](skills/zh/ba-meeting-minutes/SKILL.md) |
| **2. 業務分析** | **`ba-gap-ooa`** | 5 領域 As-Is/To-Be GAP 分析 ＋ 5 ステップ OOA（アクターとドメインオブジェクト分離） | `validate_gap_ooa.py` | [JA](skills/ja/ba-gap-ooa/SKILL.md) | [EN](skills/en/ba-gap-ooa/SKILL.md) | [VI](skills/vi/ba-gap-ooa/SKILL.md) | [ZH](skills/zh/ba-gap-ooa/SKILL.md) |
| **2. 業務分析** | **`ba-bpmn-architect`** | BPMN 2.0 業務フロー（白/黒ボックスプール、実線/破線フロー）→ 編集可能 `.drawio` XML | `validate_drawio_xml.py` | [JA](skills/ja/ba-bpmn-architect/SKILL.md) | [EN](skills/en/ba-bpmn-architect/SKILL.md) | [VI](skills/vi/ba-bpmn-architect/SKILL.md) | [ZH](skills/zh/ba-bpmn-architect/SKILL.md) |
| **2. 業務分析** | **`ba-brd-writer`** | トレーサブル BRD（`OBJ/BR/FR/NFR`）、MoSCoW `Must <= 70%`、定量 NFR、セキュリティ差し戻し | `validate_brd.py` | [JA](skills/ja/ba-brd-writer/SKILL.md) | [EN](skills/en/ba-brd-writer/SKILL.md) | [VI](skills/vi/ba-brd-writer/SKILL.md) | [ZH](skills/zh/ba-brd-writer/SKILL.md) |
| **3. 機能仕様** | **`ba-srs-writer`** | ISO/IEC/IEEE 29148 SRS/FSD（`SYS-xx`）、デシジョンテーブル、バッチ `CRON-xx`、定量 `RTO/RPO` | `validate_srs_doc.py` | [JA](skills/ja/ba-srs-writer/SKILL.md) | [EN](skills/en/ba-srs-writer/SKILL.md) | [VI](skills/vi/ba-srs-writer/SKILL.md) | [ZH](skills/zh/ba-srs-writer/SKILL.md) |
| **3. 機能仕様** | **`ba-usecase-spec`** | PlantUML ユースケース図（ログイン `<<include>>` 禁止）＋ 13 項目仕様書（`UC-xx`） | `validate_usecase_spec.py` | [JA](skills/ja/ba-usecase-spec/SKILL.md) | [EN](skills/en/ba-usecase-spec/SKILL.md) | [VI](skills/vi/ba-usecase-spec/SKILL.md) | [ZH](skills/zh/ba-usecase-spec/SKILL.md) |
| **3. 機能仕様** | **`ba-uml-state-activity`** | PlantUML 状態遷移図＆アクティビティ図 ＋ 行き止まり・到達不能状態グラフ検証 | `validate_state_puml.py` | [JA](skills/ja/ba-uml-state-activity/SKILL.md) | [EN](skills/en/ba-uml-state-activity/SKILL.md) | [VI](skills/vi/ba-uml-state-activity/SKILL.md) | [ZH](skills/zh/ba-uml-state-activity/SKILL.md) |
| **3. 機能仕様** | **`ba-user-story`** | アジャイル・ユーザーストーリー（`US-xx`）、BDD 受入条件（前提/操作/結果）、INVEST 分割 | `validate_user_stories.py` | [JA](skills/ja/ba-user-story/SKILL.md) | [EN](skills/en/ba-user-story/SKILL.md) | [VI](skills/vi/ba-user-story/SKILL.md) | [ZH](skills/zh/ba-user-story/SKILL.md) |
| **4. 基本設計** | **`ba-screen-ui-spec`** | 画面仕様書（`SCR-xx`）、必須 5 UI 状態、項目バリデーションマトリクス、二重送信防止 | `validate_screen_spec.py` | [JA](skills/ja/ba-screen-ui-spec/SKILL.md) | [EN](skills/en/ba-screen-ui-spec/SKILL.md) | [VI](skills/vi/ba-screen-ui-spec/SKILL.md) | [ZH](skills/zh/ba-screen-ui-spec/SKILL.md) |
| **4. 基本設計** | **`ba-wireframe-prototype`** | 外部 CDN ゼロ・オフライン対話型ローファイ HTML ワイヤーフレーム（5 状態切替バー付） | `validate_wireframe_html.py` | [JA](skills/ja/ba-wireframe-prototype/SKILL.md) | [EN](skills/en/ba-wireframe-prototype/SKILL.md) | [VI](skills/vi/ba-wireframe-prototype/SKILL.md) | [ZH](skills/zh/ba-wireframe-prototype/SKILL.md) |
| **4. 基本設計** | **`ba-rbac-audit-spec`** | RBAC/ABAC 権限マトリクス、四眼職務分掌（SoD）、マルチチャネル通知（`EVT-xx`）、WORM 監査ログ | `validate_rbac_matrix.py` | [JA](skills/ja/ba-rbac-audit-spec/SKILL.md) | [EN](skills/en/ba-rbac-audit-spec/SKILL.md) | [VI](skills/vi/ba-rbac-audit-spec/SKILL.md) | [ZH](skills/zh/ba-rbac-audit-spec/SKILL.md) |
| **4. 基本設計** | **`ba-erd-data-model`** | PlantUML 3NF クロウズフット ERD ＋データ辞書（`DECIMAL(19,4)` 金額、PII 暗号化、論理削除） | `validate_erd_puml.py` | [JA](skills/ja/ba-erd-data-model/SKILL.md) | [EN](skills/en/ba-erd-data-model/SKILL.md) | [VI](skills/vi/ba-erd-data-model/SKILL.md) | [ZH](skills/zh/ba-erd-data-model/SKILL.md) |
| **4. 基本設計** | **`ba-api-integration-spec`** | REST/Webhook 契約（`API-xx`）、OpenAPI 3.1、項目マッピング、冪等性、PlantUML シーケンス図 | `validate_sequence_puml.py` | [JA](skills/ja/ba-api-integration-spec/SKILL.md) | [EN](skills/en/ba-api-integration-spec/SKILL.md) | [VI](skills/vi/ba-api-integration-spec/SKILL.md) | [ZH](skills/zh/ba-api-integration-spec/SKILL.md) |
| **5. データ移行** | **`ba-sql-analytics-report`** | 本番安全診断・突合 SQL ＋ BI レポート／KPI 計算式仕様（`RPT-xx`、`T+0/T+1` 締め、JST） | `validate_sql_and_report.py` | [JA](skills/ja/ba-sql-analytics-report/SKILL.md) | [EN](skills/en/ba-sql-analytics-report/SKILL.md) | [VI](skills/vi/ba-sql-analytics-report/SKILL.md) | [ZH](skills/zh/ba-sql-analytics-report/SKILL.md) |
| **5. データ移行** | **`ba-data-migration-cutover`** | データ移行マッピング（DMS）、クレンジング隔離、`0.00` 残高突合、本番カットオーバー＆切り戻し | `validate_migration_plan.py` | [JA](skills/ja/ba-data-migration-cutover/SKILL.md) | [EN](skills/en/ba-data-migration-cutover/SKILL.md) | [VI](skills/vi/ba-data-migration-cutover/SKILL.md) | [ZH](skills/zh/ba-data-migration-cutover/SKILL.md) |
| **6. 品質・UAT** | **`ba-spec-reviewer`** | 16 項目重要度別監査（`REV-01..16`）、横断 RTM 監査、公式 `PASS/FAIL` 判定 | `audit_spec_traceability.py` | [JA](skills/ja/ba-spec-reviewer/SKILL.md) | [EN](skills/en/ba-spec-reviewer/SKILL.md) | [VI](skills/vi/ba-spec-reviewer/SKILL.md) | [ZH](skills/zh/ba-spec-reviewer/SKILL.md) |
| **6. 品質・UAT** | **`ba-uat-test-suite`** | UAT 計画、6 カテゴリテストケース（`TC-xx`：正常/代替/異常/BVA/権限/冪等）、100% RTM、サインオフ | `validate_uat_coverage.py` | [JA](skills/ja/ba-uat-test-suite/SKILL.md) | [EN](skills/en/ba-uat-test-suite/SKILL.md) | [VI](skills/vi/ba-uat-test-suite/SKILL.md) | [ZH](skills/zh/ba-uat-test-suite/SKILL.md) |
| **7. 変更統制** | **`ba-change-request-impact`** | 変更要求書（`CR-xx`）変更前後差分 ＋ 6 層影響分析、版数更新一覧、CCB 決裁 | `validate_cr_impact.py` | [JA](skills/ja/ba-change-request-impact/SKILL.md) | [EN](skills/en/ba-change-request-impact/SKILL.md) | [VI](skills/vi/ba-change-request-impact/SKILL.md) | [ZH](skills/zh/ba-change-request-impact/SKILL.md) |
| **0. BABOK 計画** | **`ba-planning-governance`** | BABOK 第 3 章 & 7.4：予測型/適応型 BA アプローチ、ガバナンス承認、要求再利用、BA KPI、ビューポイント | `validate_ba_plan.py` | [JA](skills/ja/ba-planning-governance/SKILL.md) | [EN](skills/en/ba-planning-governance/SKILL.md) | [VI](skills/vi/ba-planning-governance/SKILL.md) | [ZH](skills/zh/ba-planning-governance/SKILL.md) |
| **0. 戦略分析** | **`ba-strategy-analysis`** | BABOK 第 2・6 章：BACCM 6 概念、現状/将来状態、BMC、SWOT、5 Whys、組織レディネス、移行要求 `TRN-xx` | `validate_strategy_analysis.py` | [JA](skills/ja/ba-strategy-analysis/SKILL.md) | [EN](skills/en/ba-strategy-analysis/SKILL.md) | [VI](skills/vi/ba-strategy-analysis/SKILL.md) | [ZH](skills/zh/ba-strategy-analysis/SKILL.md) |
| **0. リスク・RAID** | **`ba-risk-analysis`** | BABOK 6.3 & 10.38：定量リスク登録簿（`RSK-xx` L×I）、リスク許容度、5 対応戦略、`ASM/CON/DEP` ログ | `validate_risk_register.py` | [JA](skills/ja/ba-risk-analysis/SKILL.md) | [EN](skills/en/ba-risk-analysis/SKILL.md) | [VI](skills/vi/ba-risk-analysis/SKILL.md) | [ZH](skills/zh/ba-risk-analysis/SKILL.md) |
| **2. 価値・ROI** | **`ba-business-case-value`** | BABOK 7.5–7.6 & 10.20/10.49：内製対購入オプション、ROI/NPV/IRR/回収期間/TCO、加重ベンダー RFP 評価 | `validate_business_case.py` | [JA](skills/ja/ba-business-case-value/SKILL.md) | [EN](skills/en/ba-business-case-value/SKILL.md) | [VI](skills/vi/ba-business-case-value/SKILL.md) | [ZH](skills/zh/ba-business-case-value/SKILL.md) |
| **3. ルール・DMN** | **`ba-decision-rules-model`** | BABOK 10.9/10.17/10.11/10.13：定義/行動ルール分離、DMN デシジョンテーブル（ヒットポリシー）、概念モデル、DFD | `validate_decision_rules.py` | [JA](skills/ja/ba-decision-rules-model/SKILL.md) | [EN](skills/en/ba-decision-rules-model/SKILL.md) | [VI](skills/vi/ba-decision-rules-model/SKILL.md) | [ZH](skills/zh/ba-decision-rules-model/SKILL.md) |
| **8. リリース後評価** | **`ba-solution-evaluation`** | BABOK 第 8 章（全 5 タスク）：4 視点 BSC、`SLIM-xx` 対 `ELIM-xx`、サンクコスト規律、価値向上施策 | `validate_solution_eval.py` | [JA](skills/ja/ba-solution-evaluation/SKILL.md) | [EN](skills/en/ba-solution-evaluation/SKILL.md) | [VI](skills/vi/ba-solution-evaluation/SKILL.md) | [ZH](skills/zh/ba-solution-evaluation/SKILL.md) |
| **4. AI / LLM** | **`ba-ai-agent-requirements`** | AI/LLM/RAG・エージェント要件（`AI-xx`）、ゴールデン評価、ハルシネーション・レイテンシ・コスト SLO、HITL | `validate_ai_agent_spec.py` | [JA](skills/ja/ba-ai-agent-requirements/SKILL.md) | [EN](skills/en/ba-ai-agent-requirements/SKILL.md) | [VI](skills/vi/ba-ai-agent-requirements/SKILL.md) | [ZH](skills/zh/ba-ai-agent-requirements/SKILL.md) |
| **4. 個人情報・DPIA** | **`ba-compliance-privacy-spec`** | 個人情報台帳（`PII-xx`）、APPI/GDPR/PDPA/政令 13 号/PIPL 法的根拠・同意、保存・DSAR 削除 SLA、DPIA | `validate_privacy_compliance.py` | [JA](skills/ja/ba-compliance-privacy-spec/SKILL.md) | [EN](skills/en/ba-compliance-privacy-spec/SKILL.md) | [VI](skills/vi/ba-compliance-privacy-spec/SKILL.md) | [ZH](skills/zh/ba-compliance-privacy-spec/SKILL.md) |
| **4. 非同期イベント** | **`ba-event-architecture-spec`** | イベント駆動（`DE-xx`）、Kafka/PubSub パーティションキー、AsyncAPI、Outbox 冪等性、DLQ、結果整合性 UX | `validate_event_spec.py` | [JA](skills/ja/ba-event-architecture-spec/SKILL.md) | [EN](skills/en/ba-event-architecture-spec/SKILL.md) | [VI](skills/vi/ba-event-architecture-spec/SKILL.md) | [ZH](skills/zh/ba-event-architecture-spec/SKILL.md) |
| **7. 本番稼働準備** | **`ba-release-readiness-training`** | 運用準備レビュー（`ORR-xx`）、カナリア・キルスイッチ、役割別 SOP・研修、ハイパーケア L1/L2/L3 SLA | `validate_release_readiness.py` | [JA](skills/ja/ba-release-readiness-training/SKILL.md) | [EN](skills/en/ba-release-readiness-training/SKILL.md) | [VI](skills/vi/ba-release-readiness-training/SKILL.md) | [ZH](skills/zh/ba-release-readiness-training/SKILL.md) |

---

## マルチプラットフォーム導入

```bash
git clone https://github.com/Faewon/itba-agent-skills.git
cd itba-agent-skills

# macOS / Linux：全 27 日本語 5 コンポーネントスキルをグローバル導入（Antigravity / Claude / Cursor / Copilot / Codex / Windsurf）
./scripts/install.sh --lang ja --target antigravity --global

# プロジェクトワークスペースへ特定スキルのみ選択導入
./scripts/install.sh --lang ja --target claude --skill ba-brd-writer,ba-erd-data-model --workspace /path/to/project

# Windows PowerShell 導入
.\scripts\install.ps1 -Lang ja -Target cursor -Global
```

---

## オフライン Word (`.docx`) / Excel (`.xlsx`) 出力

```bash
python3 scripts/export_office.py --docx examples/ekyc-onboarding/ -o ./out/ekyc-spec.docx
python3 scripts/export_office.py --xlsx examples/ekyc-onboarding/ -o ./out/ekyc-tables.xlsx
```

---

## 自動検証と CI

```bash
python3 scripts/validate_skills.py
python3 scripts/validate_data.py
python3 scripts/validate_triggers.py
python3 -m unittest discover -s tests -v
```

---

## ライセンス

MIT License — 詳細は [LICENSE](LICENSE) を参照してください。
