---
name: ba-wireframe-prototype
description: >-
  「HTML ワイヤーフレーム」「対話型プロトタイプ」「クリック可能なモック」「ローファイモック」
  の依頼で使用する。画面仕様書（SCR-xx）に基づき、外部CDNゼロ・オフライン単体で動作するロ
  ーファイ対話型HTML ワイヤーフレームプロトタイプを生成する。リアルタイム5状態切替ツールバー
  （データあり/成功、空状態、ローディング、エラー、読み取り専用）、モノクロ設計図スタイル、インラ
  イン BA トレーサビリティ注釈（FR-xx、BR-xx）を備え、scripts/validat
  e_wireframe_html.py で検証する。
license: MIT
compatibility: Python 3.9+ (stdlib only, zero external dependencies)
metadata:
  author: Faewon
  version: "1.1.0"
  category: technical-design
  sdlc_phase: phase-4-technical-design
---

# オフライン対話型ローファイ HTML ワイヤーフレームスペシャリスト

## 目的と適用コンテキスト
画面仕様書（`SCR-xx`）を外部ネットワーク不要の単一 `.html` ファイルとして具象化し、レビュー会議で関係者が **5 つの UI 状態すべてをリアルタイムにクリック切替** して合意形成できるローファイプロトタイプを作成します。

### 同梱リソース（5 コンポーネント構成）
- **HTML ワイヤーフレームテンプレート：** [templates/wireframe-template.html](./templates/wireframe-template.html)
- **ローファイ設計ルール：** [references/wireframe-lofi-rules.md](./references/wireframe-lofi-rules.md)
- **実例ガイド：** [references/worked-example-ekyc-wireframe.md](./references/worked-example-ekyc-wireframe.md)
- **ワイヤーフレームトークン設定：** [assets/wireframe-tokens-config.json](./assets/wireframe-tokens-config.json)
- **決定論的 HTML 検証スクリプト：** [scripts/validate_wireframe_html.py](./scripts/validate_wireframe_html.py)

### 使用しないケース（ネガティブルーティング）
- **詳細な項目正規表現・エラーコード表の作成** → 先に `ba-screen-ui-spec` を使用。
- **本番フロントエンド UI 実装やブランドビジュアルデザイン** → 対象外。

## ワークフロー

1. **完全オフライン単一 HTML 構成：** 全 CSS と Vanilla JS をインライン記述し、`http://` / `https://` 外部 CDN 参照を一切排除します。
2. **5 状態切替パネル（`data-state`）の実装：** [templates/wireframe-template.html](./templates/wireframe-template.html) に従い、`success` / `empty` / `loading` / `error` / `readonly` の 5 パネルすべてを実装します。
3. **BA トレーサビリティ注釈サイドバーの併設：** `SCR-xx`、`FR-xx`、`BR-xx`、`API-xx`、デバウンス仕様、`[要確認]` を併記します（[references/wireframe-lofi-rules.md](./references/wireframe-lofi-rules.md) 参照）。
4. **決定論的 HTML 検証：**
   ```bash
   python3 ./scripts/validate_wireframe_html.py <path/to/wireframe.html>
   ```

## Anti-Patterns・禁止事項
- **外部 CDN（Google Fonts、Tailwind CDN 等）を読み込まない：** 閉域網・オフライン環境で崩れます。
- **5 つの `data-state` パネルのいずれかを欠落させない。**
- **過度な装飾カラーで業務レビューの論点を逸らさない。**

## 期待される成果物
1. [scripts/validate_wireframe_html.py](./scripts/validate_wireframe_html.py) 検証済みのオフライン `.html` ワイヤーフレーム。
2. **次工程ハンドオフ：** 合意後、`ba-screen-ui-spec` を凍結して `ba-api-integration-spec` へ連携。
