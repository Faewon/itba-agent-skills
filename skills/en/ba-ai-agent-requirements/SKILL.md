---
name: ba-ai-agent-requirements
description: >-
  Specify production AI, LLM, RAG, and Agentic system requirements (AI-xx),
  golden evaluation datasets, quantified accuracy/hallucination/latency/token-cost
  SLOs, prompt-injection and refusal guardrails, RAG freshness/citation contracts,
  and Human-in-the-Loop (HITL) escalation workflows. Use when defining AI copilot,
  chatbot, RAG search, or autonomous agent product specs. Do NOT use for classic
  deterministic rule tables (use ba-decision-rules-model) or standard REST APIs
  (use ba-api-integration-spec).
license: MIT
compatibility: Designed for AI coding agents supporting the agentskills.io 5-component specification
metadata:
  author: itba-agent-skills
  version: \"1.1.0\"
  language: en
  category: business-analysis
---

# AI / LLM & Agentic System Requirements Specification (`AI-xx`)

## When NOT to Use This Skill
- For deterministic business rule tables or DMN decision models -> use `ba-decision-rules-model`.
- For standard CRUD REST/Webhook payloads -> use `ba-api-integration-spec`.
- For GDPR/PDPA/Decree 13 legal DPIA matrices -> use `ba-compliance-privacy-spec`.

## Input Discovery Gate
Before drafting, confirm: (1) AI task type (RAG Q&A, classification, extraction, tool-calling agent), (2) authoritative knowledge sources & refresh cadence, (3) unacceptable failure modes (hallucination, unauthorized tool action, PII leakage), and (4) cost/latency budget. Mark missing facts `[TO BE CONFIRMED]`.

## Execution Workflow
1. **Define AI Capability & Scope (`AI-xx`):** Follow [references/ai-agent-requirements-guide.md](./references/ai-agent-requirements-guide.md) and [references/worked-example-rag-support-agent.md](./references/worked-example-rag-support-agent.md) to separate deterministic workflow steps from probabilistic LLM reasoning.
2. **Quantify Evaluation SLOs & Golden Dataset:** Populate [templates/ai-agent-spec-template.md](./templates/ai-agent-spec-template.md) with explicit accuracy/faithfulness, hallucination ceiling, p95 latency, and token-cost caps aligned with [assets/ai-eval-rubric.json](./assets/ai-eval-rubric.json).
3. **Specify RAG Citation, Guardrails & HITL Fallback:** Document source freshness SLA, mandatory citation format, prompt-injection & refusal policies, tool-call authorization limits, PII redaction before model egress, and Human-in-the-Loop escalation triggers.
4. **Deterministic Validation Gate:**
   ```bash
   python3 ./scripts/validate_ai_agent_spec.py <path/to/ai-agent-spec.md>
   ```

## Anti-Patterns & Guardrails
- **NEVER write unquantified AI quality goals** like *"AI gives accurate, helpful answers"* — require golden dataset size (`>= 100` cases), faithfulness `>= 95%`, hallucination `< 2%`, and p95 latency/cost caps.
- **NEVER allow autonomous high-risk tool execution** (refunds, account deletion, wire transfers) without explicit HITL confirmation and idempotency checks.
- **NEVER send unredacted PII/credentials to external LLM endpoints** without documented redaction and zero-retention contractual controls.
- **NEVER invent benchmark thresholds:** flag unconfirmed numbers with `[TO BE CONFIRMED]`.

## Deliverables
1. Verified AI/Agentic Specification (`AI-xx`) passing [scripts/validate_ai_agent_spec.py](./scripts/validate_ai_agent_spec.py).
