---
name: ba-ai-agent-requirements
description: >-
  AI コパイロットや RAGチャットボット設計時に使用してください。本番 AI・LLM・RAG・
  エージェントシステムの要件仕様（AI-xx）、ゴールデン評価データセット、定量化された精度・ハル
  シネーション率・p95 レイテンシ・トークンコスト
  SLO、プロンプトインジェクション対策および拒否ガードレール、RAG 引用契約、Human-in
  -the-Loop（HITL）エスカレーションを定義します。決定論的ルール表（ba-decisi
  on-rules-model）や通常の REST
  API（ba-api-integration-spec）には使用しないでください。
license: MIT
compatibility: Designed for AI coding agents supporting the agentskills.io 5-component specification
metadata:
  author: itba-agent-skills
  version: "1.1.0"
  language: ja
  category: business-analysis
---

# AI / LLM・エージェントシステム要件仕様（`AI-xx`）

## このスキルを使用しないケース
- 決定論的ビジネスルールや DMN デシジョンテーブル -> `ba-decision-rules-model` を使用。
- 通常の同期 REST/Webhook API 契約 -> `ba-api-integration-spec` を使用。
- 個人情報保護法（APPI）・GDPR の DPIA 影響評価 -> `ba-compliance-privacy-spec` を使用。

## 入力ディスカバリーゲート
作成前に (1) AI タスク種別（RAG Q&A、分類、抽出、ツール実行エージェント）、(2) 権威ある知識ソースと更新周期、(3) 許容不能な失敗モード（ハルシネーション、無認可ツール実行、個人情報漏えい）、(4) コスト・レイテンシ上限を確認します。未確定項目は `[要確認]` と明記します。

## 実行ワークフロー
1. **AI 能力と境界の定義（`AI-xx`）：** [references/ai-agent-requirements-guide.md](./references/ai-agent-requirements-guide.md) および [references/worked-example-rag-support-agent.md](./references/worked-example-rag-support-agent.md) に従い、決定論的処理と確率的 LLM 推論を分離します。
2. **ゴールデン評価データセットと SLO の定量化：** [assets/ai-eval-rubric.json](./assets/ai-eval-rubric.json) に準拠して [templates/ai-agent-spec-template.md](./templates/ai-agent-spec-template.md) を作成します。
3. **RAG 引用・ガードレール・HITL フォールバック定義：** 更新 SLA、インジェクション防御、PII マスキング、有人切替条件を明記します。
4. **決定論的検証ゲート：**
   ```bash
   python3 ./scripts/validate_ai_agent_spec.py <path/to/ai-agent-spec.md>
   ```

## Anti-Patterns・禁止事項
- **「正確で親切に回答する」等の曖昧な品質目標を書かない：** ゴールデン評価セット（`>= 100` 件）、忠実度 `>= 95%`、ハルシネーション `<= 2%`、p95 レイテンシ、トークンコスト上限を定量化します。
- **高リスク更新操作（返金・解約・送金）を HITL 承認なしで自動実行させない。**
- **未マスキングの PII・認証情報を外部 LLM へ送信しない：** 必ずマスキングとゼロデータ保持（ZDR）契約を義務付けます。
- **未確定の数値を捏造しない：** `[要確認]` を付与します。

## 期待される成果物
1. [scripts/validate_ai_agent_spec.py](./scripts/validate_ai_agent_spec.py) 検証済みの AI・エージェント要件仕様書（`AI-xx`）。
