# Reference: AI / LLM & Agentic System Requirements Engineering Guide

## 1. Separating Deterministic Logic from Probabilistic AI
- **Keep Deterministic:** Pricing formulas, RBAC checks, ledger debits, compliance eligibility rules (`ba-decision-rules-model`).
- **Use AI/LLM:** Intent classification, grounded RAG Q&A, document summarization, structured extraction with schema validation, and guarded tool orchestration.

## 2. Mandatory Evaluation & Safety Dimensions
1. **Golden Eval Set:** Minimum `100` curated test prompts covering happy path, out-of-scope refusals, ambiguous queries, and adversarial prompt injections.
2. **RAG Contract:** Specify index refresh SLA (e.g., `<= 15 min` after policy update), mandatory clickable citations, and "I cannot verify this from approved sources" refusal fallback.
3. **Tool-Call Safety:** Read-only tools may run automatically; state-mutating tools require deterministic validation, `Idempotency-Key`, and explicit HITL confirmation.
4. **PII & Privacy:** Mask National IDs, PANs, passwords, and medical diagnoses before sending prompts to third-party LLM providers; require zero-data-retention (ZDR) agreements.
