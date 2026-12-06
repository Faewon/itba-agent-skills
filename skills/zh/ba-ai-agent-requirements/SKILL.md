---
name: ba-ai-agent-requirements
description: >-
  适用于 AI 副驾驶、客服机器人或自主智能体需求设计。编写生产级 AI、LLM、RAG
  与智能体（Agentic）系统需求规格（AI-xx），涵盖黄金评测集（Golden Eval
  Dataset）、量化准确率/幻觉率/p95 延迟/Token 成本
  SLO、提示词注入防御与越界拒答护栏、RAG
  知识刷新与强制引用契约，以及人工介入（HITL）升级兜底流程。切勿用于确定性规则表（请用
  ba-decision-rules-model）或常规 REST
  API（请用ba-api-integration-spec）。
license: MIT
compatibility: Designed for AI coding agents supporting the agentskills.io 5-component specification
metadata:
  author: itba-agent-skills
  version: "1.1.0"
  language: zh
  category: business-analysis
---

# AI / LLM 与智能体系统需求规格（`AI-xx`）

## 切勿使用本技能的场景
- 确定性业务规则或 DMN 决策表 -> 请用 `ba-decision-rules-model`。
- 常规同步 REST/Webhook 接口 -> 请用 `ba-api-integration-spec`。
- 隐私合规与 DPIA 影响评估 -> 请用 `ba-compliance-privacy-spec`。

## 输入调研关卡
起草前需确认：(1) AI 任务形态（RAG 问答、分类、抽取、工具调用智能体），(2) 权威知识源与更新时效，(3) 不可接受的失效模式（幻觉、越权调用工具、PII 泄露），(4) 延迟与 Token 成本预算。缺失信息一律标注 `[待确认]`。

## 执行工作流
1. **界定 AI 能力与边界（`AI-xx`）：** 参照 [references/ai-agent-requirements-guide.md](./references/ai-agent-requirements-guide.md) 与 [references/worked-example-rag-support-agent.md](./references/worked-example-rag-support-agent.md)，严格区分确定性逻辑与概率型 LLM 推理。
2. **量化评测集与 SLO：** 填充 [templates/ai-agent-spec-template.md](./templates/ai-agent-spec-template.md)，依据 [assets/ai-eval-rubric.json](./assets/ai-eval-rubric.json) 设定忠实度、幻觉率上限、p95 延迟与 Token 成本上限。
3. **定义 RAG 引用、护栏与 HITL 兜底：** 写明索引刷新 SLA、防注入与拒答策略、PII 脱敏出境红线及人工接管触发条件。
4. **确定性脚本校验：**
   ```bash
   python3 ./scripts/validate_ai_agent_spec.py <path/to/ai-agent-spec.md>
   ```

## Anti-Patterns 与业务红线
- **严禁撰写空泛 AI 指标**（如“回答准确好用”）——必须量化黄金评测集规模（`>= 100` 例）、忠实度 `>= 95%`、幻觉率 `<= 2%`、p95 延迟与 Token 成本上限。
- **严禁允许智能体无人工确认执行高风险写操作**（退款、销户、转账）。
- **严禁向外部大模型明文传输 PII/凭证**——必须先脱敏并签署零数据留存（ZDR）条款。
- **严禁杜撰评测阈值：** 未定参数标注 `[待确认]`。

## 预期交付物
1. 通过 [scripts/validate_ai_agent_spec.py](./scripts/validate_ai_agent_spec.py) 校验的 AI/智能体需求规格书（`AI-xx`）。
