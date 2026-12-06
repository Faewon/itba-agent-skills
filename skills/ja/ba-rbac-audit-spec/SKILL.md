---
name: ba-rbac-audit-spec
description: >-
  「RBAC 権限マトリクス」「権限一覧」「四眼チェック」「職務分掌
  SoD」「通知マトリクス」「監査ログ仕様」「RBAC matrix」の依頼で使用する。エンタープ
  ライズ向けアクセス制御（C/R/U/D/承認/エクスポートおよびテナント/支店データ範囲を含むR
  BAC/ABAC 権限マトリクス）、職務分掌（SoD / 四眼チェック
  Maker-Checker 統制）、マルチチャネル通知マトリクス（EVT-xx：Push、SMS
  、メール、アプリ内通知および代替フォールバック）、PII マスキング付き改ざん不可 WORM
  監査ログスキーマを設計する。
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: "1.1.0"
  category: technical-design
  sdlc_phase: phase-4-technical-design
---

# RBAC/ABAC 権限統制・四眼チェック（SoD）・監査ログスペシャリスト

## 目的と適用コンテキスト
内部統制・情報セキュリティ監査に耐えるアクセス制御仕様を策定します。**起票者（Maker）と承認者（Checker）の職務分掌（SoD）** を厳格に強制し、フォールバック経路付きのイベント通知マトリクス（`EVT-xx`）および PII マスキング＋ WORM 改ざん不可監査ログを定義します。

### 同梱リソース（5 コンポーネント構成）
- **権限・通知・監査テンプレート：** [templates/rbac-notification-audit-template.md](./templates/rbac-notification-audit-template.md)
- **RBAC / SoD / 監査設計規範：** [references/rbac-sod-notification-audit.md](./references/rbac-sod-notification-audit.md)
- **実例（運用管理画面ガバナンス）：** [references/worked-example-ops-rbac.md](./references/worked-example-ops-rbac.md)
- **監査ログ JSON スキーマ：** [assets/audit-log-schema.json](./assets/audit-log-schema.json)
- **決定論的検証スクリプト：** [scripts/validate_rbac_matrix.py](./scripts/validate_rbac_matrix.py)

### 使用しないケース（ネガティブルーティング）
- **データベース物理スキーマ ERD 設計** → `ba-erd-data-model` を使用。
- **画面項目バリデーション定義** → `ba-screen-ui-spec` を使用。

## ワークフロー

1. **RBAC/ABAC 権限マトリクス作成と四眼チェック（SoD）強制：**
   - 全ロールに対して **作成／起票（Maker）**・閲覧・更新・**承認／決裁（Checker）**・出力・データ範囲（ABAC）を定義します。
   - システムバッチ以外の人間ロールが同一リソースで「作成」と「承認」の両方を保有することを原則禁止します（例外承認時は同行に `SOD_OVERRIDE: <理由>` を明記）。

2. **マルチチャネル通知マトリクス（`EVT-01..`）：** 主チャネルと **代替チャネル（フォールバック）** を明記し、通知本文から機密 PII を排除します。
3. **WORM 改ざん不可監査ログ定義：** [assets/audit-log-schema.json](./assets/audit-log-schema.json) および [references/rbac-sod-notification-audit.md](./references/rbac-sod-notification-audit.md) に従い、PII マスキング・追記専用・長期保存期間（例：`5 年`）を明記します。
4. **決定論的スクリプト検証：**
   ```bash
   python3 ./scripts/validate_rbac_matrix.py <path/to/rbac-audit.md>
   ```

## Anti-Patterns・禁止事項
- **管理ロールへ起票権限と承認権限を同時付与して四眼原則（SoD）を破らない。**
- **フォールバック経路なしの単一 Push 通知に依存しない。**
- **監査ログへ平文パスワード・生 PII を出力しない、また業務管理者による削除を許可しない。**

## 期待される成果物
1. [scripts/validate_rbac_matrix.py](./scripts/validate_rbac_matrix.py) 検証済みの権限・通知・監査ログ仕様書。
2. **次工程ハンドオフ：** `ba-erd-data-model` および `ba-api-integration-spec` へ連携。
