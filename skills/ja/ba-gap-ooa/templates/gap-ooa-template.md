# 5 領域 GAP 分析・オブジェクト指向分析（OOA）定義書

- **プロジェクト名：** `<プロジェクト名>`
- **版数：** `v1.0`

---

## 1. 5 領域 GAP 分析表（5-Dimension GAP Analysis）

| GAP ID | 領域（観点） | 現行（As-Is） | 将来像（To-Be） | 識別されたギャップ | 対応施策 |
| :-: | :--- | :--- | :--- | :--- | :--- |
| `GAP-01` | プロセス（Process） | 紙申請とメールによる手動回覧 | オンライン完結＋例外案件の四眼審査 | 例外分岐と SLA エスカレーション手順が未整備 | BPMN 2.0 業務フロー再設計と SLA 導入 |
| `GAP-02` | システム（System） | 管理画面がなく Excel で進捗管理 | 審査キュー・標準却下コード付き管理画面 | 状態遷移統制と入力検証機能の欠如 | Ops Portal 画面仕様とバリデーション実装 |
| `GAP-03` | データ（Data） | 本人確認番号の重複登録・平文保管 | 一意ハッシュ制約＋PII AES-256 暗号化 | 既存データの欠損値・重複レコード | クレンジング・隔離・暗号化移行計画の策定 |
| `GAP-04` | 外部連携（Integration） | CSV 手動出力による日次バッチ連携 | リアルタイム REST API（冪等キー必須） | タイムアウト時のリトライ・照合設計の欠如 | 同期・非同期 API 契約と照合キュー実装 |
| `GAP-05` | 人員・運用（People & Operations） | 同一担当者が登録と承認を兼任 | 作成者／承認者の四眼職務分掌と教育完了 | 新規管理画面と SoD 運用の習熟不足 | 運用 SOP 整備と UAT 前実務トレーニング |

---

## 2. 外部アクター定義（Actors）

| アクター ID | アクター名 | 種別 | 主な責務 |
| :-: | :--- | :---: | :--- |
| `ACT-01` | 個人顧客 | ユーザー | モバイルアプリから申請送信・再提出・進捗確認 |
| `ACT-02` | 運用一次審査担当（Maker） | ユーザー | 例外案件の証憑確認と一次検証入力 |
| `ACT-03` | 運用承認責任者（Checker） | ユーザー | 四眼原則に基づく最終承認または却下判断 |
| `ACT-04` | 外部 OCR / 生体認証サービス | 外部システム | 券面解析と生体判定スコア返却 |

---

## 3. OOA ドメインオブジェクト定義（Domain Objects）

| オブジェクト | 属性（Attributes） | メソッド / 振る舞い（Methods / Behaviors） | 関連 |
| :--- | :--- | :--- | :--- |
| `Application（申込案件）` | `application_id`, `customer_id`, `status`, `submitted_at`, `reject_reason_code` | `submit()`, `routeToManualReview()`, `approve()`, `reject()` | `AuditEvent` と 1:N |
| `CustomerAccount（顧客口座）` | `account_id`, `cif_no`, `account_status`, `created_at` | `activate()`, `freeze()`, `close()` | 承認済み `Application` から生成 |
| `AuditEvent（監査ログ）` | `event_id`, `actor_id`, `action`, `timestamp`, `source_ip` | `appendRecord()`, `exportMaskedTrail()` | 追記専用（改ざん不可） |
