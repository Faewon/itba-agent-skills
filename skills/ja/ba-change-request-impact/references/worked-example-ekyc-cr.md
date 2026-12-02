# 実例：`CR-01` — eKYC 本人確認書類への在留カード対応追加

- **影響：** 外部 OCR パートナー API 種別追加（Layer 5）、`customer.id_type` 列追加と既存行バックフィル（Layer 4）、UAT 回帰 6 件・追加 `8 人日`（Layer 6）。
- **CCB 判定：** Phase 1.0 納期死守のため Phase 1.1 へ保留（`Defer`）。
