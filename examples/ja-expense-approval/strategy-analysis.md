# 戦略分析（Strategy Analysis）— B2B SaaS 経費精算承認システム

- **関連プロジェクト：** B2B SaaS 経費精算承認システム（`DOM-04` / `OBJ-01`）

## 1. 現状分析（Current State — As-Is & BACCM Framing）
- **BACCM:** **Need** = 締め処理短縮と統制強化 / **Change** = 紙精算からマルチテナント自動化へ / **Solution** = 経費精算承認 SaaS / **Stakeholder** = 従業員・承認者・経理 / **Value** = 締め時間 `80%` 削減 / **Context** = 内部統制・電子帳簿保存法対応。
- **現状課題：** 紙・Excel ベースでの経費申請とメール承認により、月次締め処理に `5 営業日` を要し、差し戻し率が `18%` に達している。
- **根本原因（5 Whys）：** 入力時バリデーションと証憑チェックが欠如しており、承認者が自己承認を機械的に防ぐ仕組み（SoD）も存在しない。

## 2. 将来像（Future State — To-Be）
- **目標状態：** マルチテナント SaaS 上で `FR-01`〜`FR-03` を自動化し、月次締め処理時間を `<= 1 営業日`、差し戻し率を `< 3%` に削減する。
- **成功指標（KPI）：** 承認リードタイム `p95 <= 24 時間`、監査ログ欠損率 `0%`。

## 3. リスク評価（Risk Assessment）
| リスク ID | リスク内容 | 対策（Mitigation / Treatment） |
| :-: | :--- | :--- |
| `RSK-01` | テナント間のデータ越境参照 | `tenant_id` 強制フィルタと自動化結合テスト（Mitigate） |
| `RSK-02` | 月次締め日アクセス集中によるタイムアウト | 読み取りレプリカと非同期 CSV エクスポート（Mitigate） |

## 4. 移行要件（Transition Requirements — `TRN-xx`）
- `TRN-01`：現行 Excel 精算台帳の過去 `12 か月` 分データ移行と残高突合（差異 `0.00`）。
- `TRN-02`：経理担当者・部門承認者向け `60 分` 運用トレーニングおよびロール別 SOP 配布。

## 5. 変更戦略および組織準備度評価（Change Strategy & Enterprise Readiness Assessment）
- **Enterprise Readiness Assessment：** 経理部門のデジタル承認受容度は高く（準備度スコア `85%`）、主要ギャップは承認権限マトリクス整備と SOP 研修の 2 点。
- **SWOT Analysis：**
  - **Strengths:** 既存の社内 SSO・経理 ERP 連携基盤を活用可能。
  - **Weaknesses:** 部門ごとのローカル Excel ルールが散在している。
  - **Opportunities:** 月次締めを `<= 1 営業日` へ短縮し内部統制監査を自動化。
  - **Threats:** 移行初期の現場抵抗および繁忙期の問い合わせ増加。
- 経理部門パイロット（2 週間）→ 全社段階展開（Canary）→ 旧 Excel ワークフロー廃止の 3 段階で移行する。
