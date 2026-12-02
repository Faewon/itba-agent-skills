# リファレンス：ITBA 16 項目重要度別監査基準（`REV-01..REV-16`）

| ID | 重要度 | 監査チェック内容 |
| :-: | :---: | :--- |
| `REV-01` | Critical | 未解決 `[要確認]` / `[TO BE CONFIRMED]` の残存有無 |
| `REV-02` | Critical | 双方向 RTM トレーサビリティ（全 `FR-xx` が `SYS/UC/US`・`TC-xx` へ接続） |
| `REV-03` | Critical | セキュリティ・個人情報保護（外部チャット代理受領禁止、PII 暗号化、監査ログ） |
| `REV-04` | Critical | 職務分掌（SoD / 四眼チェック Maker–Checker 分離） |
| `REV-05` | Critical | 金融精度（`DECIMAL` 必須、`FLOAT` 禁止）および書込 API の `Idempotency-Key` |
| `REV-06` | Major | BRD MoSCoW 規律（`Must <= 70%`） |
| `REV-07` | Major | NFR 定量化（性能・CCU・稼働率・`RTO/RPO` 数値明記） |
| `REV-08` | Major | 顧客アプリと運用管理画面（Ops Portal）の明確分離 |
| `REV-09` | Major | ステークホルダー登録簿の戦略担当がデリバリー側ロール限定であること |
| `REV-10` | Major | 状態遷移図に行き止まり状態・到達不能状態がないこと |
| `REV-11` | Major | ユースケース図で `<<include>> ログイン` がなく、トリガーと事前条件が分離されていること |
| `REV-12` | Major | 画面仕様が 5 UI 状態と二重送信防止（デバウンス）を網羅していること |
| `REV-13` | Major | API タイムアウト時の `PENDING_RECONCILIATION` 退避と Webhook HMAC 署名検証 |
| `REV-14` | Major | バッチ `CRON-xx` のスケジュール・分散ロック・リトライ・DLQ アラート完備 |
| `REV-15` | Major | データ移行の件数＋`0.00` 金額突合ゲートと切り戻し手順完備 |
| `REV-16` | Minor | 用語一貫性、標準エラーコード、版数履歴の整備 |
