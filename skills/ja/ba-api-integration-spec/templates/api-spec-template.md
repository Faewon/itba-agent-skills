# REST API 連携仕様書（`API-01`）

- **API ID：** `API-01`
- **エンドポイント：** `POST /api/v1/transactions`
- **認証・ヘッダー：** Bearer JWT ＋ 必須ヘッダー `Idempotency-Key`
- **関連要件：** `FR-01`, `SYS-01`, `SCR-01`

## 1. ソース・ターゲット項目マッピング表（Field Mapping）

| リクエスト項目（JSON） | 格納先（DB / コア） | 型 | 必須 | 変換・Null 処理ルール |
| :--- | :--- | :---: | :-: | :--- |
| `header.Idempotency-Key` | `transaction_ledger.idempotency_key` | `UUID` | 必須 | UUIDv4 形式検証、24 時間重複キャッシュ |
| `body.account_id` | `transaction_ledger.account_id` | `UUID` | 必須 | 口座実在かつ `ACTIVE` 検証 |
| `body.amount` | `transaction_ledger.amount` | `STRING -> DECIMAL(19,4)` | 必須 | 浮動小数点禁止、文字列から固定小数点へ変換 |

## 2. HTTP・業務エラーカタログ

| HTTP | 業務エラーコード | 発生条件 | クライアント動作 |
| :-: | :--- | :--- | :--- |
| `201` | `SUCCESS` | 処理および記帳完了 | 受付完了画面を表示 |
| `202` | `PENDING_RECONCILIATION` | 外部連携タイムアウト／5xx | 処理中メッセージ表示・非同期照合待ち |
| `422` | `ERR_UNDERAGE_BR01` | 業務ルール違反 | 入力画面に留まり行内エラー表示 |

## 3. 耐障害・セキュリティ設定
- 外部連携接続タイムアウト `2s`・読取タイムアウト `8s`、指数バックオフ最大 2 回リトライ。
- Webhook は `X-Signature`（HMAC-SHA256）および 5 分タイムスタンプ窓で検証。
