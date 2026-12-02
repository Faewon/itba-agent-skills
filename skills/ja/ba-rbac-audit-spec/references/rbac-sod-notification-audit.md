# リファレンス：RBAC/ABAC・四眼チェック（SoD）・WORM 監査ログ基準

1. **職務分掌（SoD / 4-Eyes）：** 送金、口座最終承認、凍結解除などの重要操作は Maker（起票・一次検証）と Checker（承認・決裁）を分離し、`checker_id != maker_id` をサーバー側で検証する。
2. **代替チャネル（Fallback）：** 重要イベント（`EVT-xx`）は Push 不達時の SMS／メールフォールバックを必ず定義する。
3. **WORM 監査ログ：** `INSERT` のみ許可（`UPDATE`/`DELETE` 禁止）、PII マスキング適用、法令準拠の保存期間（`5 年`以上）を規定する。
