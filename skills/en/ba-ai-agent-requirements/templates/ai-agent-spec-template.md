# AI / LLM & Agentic System Requirements Specification

## 1. AI Capabilities & Scope (`AI-xx`)
| AI ID | Capability | Mode | Authoritative Sources | Tool Permissions |
| :-: | :--- | :---: | :--- | :--- |
| `AI-01` | Grounded Knowledge Base Q&A | RAG | Approved Policy KB (refresh `<= 15 min`) | Read-only search |
| `AI-02` | Structured Ticket Triage | Extraction | Incoming Support Ticket JSON | Tag & route only (no state mutation) |

## 2. Golden Evaluation Dataset & Quantified SLOs
| Metric | Target SLO | Evaluation Method | Release Gate |
| :--- | :-: | :--- | :-: |
| Grounded Faithfulness / Accuracy | `>= 95%` | 150-case Golden Eval Dataset | Blocker |
| Hallucination Rate | `<= 2.0%` | Automated citation judge + human QA sample | Blocker |
| End-to-End Latency (`p95`) | `<= 3.0s` | Load test at `200` concurrent sessions | Blocker |
| Blended Token Cost | `<= $0.015` / query | Input + output token budget cap (`4,096` tokens) | Blocker |

## 3. Guardrails, Prompt-Injection & Refusal Policy
- **Prompt-Injection Defense:** Isolate untrusted user/document input from system instructions; block `>= 99%` of red-team adversarial cases.
- **Out-of-Scope Refusal:** Return standardized refusal message whenever retrieved citations fall below confidence `0.75`.

## 4. Human-in-the-Loop (HITL) Escalation & Fallback
- Automatically hand off to human support queue (`fallback`) when confidence `< 0.75`, tool execution fails twice, or user requests regulated financial/account changes.

## 5. PII Redaction & Model Privacy Boundary
- Redact National ID, phone, email, and payment card numbers before LLM egress; enforce zero-data-retention (ZDR) contract and immutable prompt/response audit logging (redacted).
