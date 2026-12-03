# Business Requirements Document (BRD) — Enterprise AI Support Copilot

- **Version:** `v1.1 (Sign-Off)`
- **Domain:** Enterprise AI Agent & RAG Knowledge Platform (`DOM-11`)

## 1. Business Objectives
- `OBJ-01`: Deflect `>= 45%` of Tier-1 customer support tickets via grounded RAG answers while maintaining CSAT `>= 4.5 / 5.0` and zero PII leakage.
- `OBJ-02`: Reduce average agent handle time (AHT) for escalated Tier-2 tickets from `12 min` to `<= 6 min` via structured HITL handoff summaries.

## 2. Scope (Channel Split)
- **Customer Support Chat UI:** Grounded RAG Q&A with inline citations, confidence-gated HITL escalation, and thumbs-up/down feedback.
- **AI Governance & Ops Console:** Golden Eval dataset management, prompt version release, HITL escalation queue, DSAR erasure execution, and instant kill-switch.
- **Out-of-Scope (Phase 1):** Autonomous refund disbursement without human approval; voice call transcription.

## 3. Business Rules (`BR-xx`)
| BR ID | Rule | Condition |
| :-: | :--- | :--- |
| `BR-01` | Pre-Egress PII Redaction | All user prompts must pass deterministic regex + NER PII masking before calling any external LLM endpoint. |
| `BR-02` | Confidence-Gated HITL Fallback | When retrieval relevance `< 0.72` or refusal guardrail triggers, the system must suppress LLM synthesis and route to a human agent within `<= 3s`. |
| `BR-03` | Idempotent Event Publishing | Ticket escalation and feedback events must use the Transactional Outbox pattern with unique `event_id` deduplication. |

## 4. Functional Requirements (`FR-xx` — MoSCoW)
| FR ID | Channel | Requirement | Priority | Linked BR |
| :-: | :---: | :--- | :---: | :---: |
| `FR-01` | Chat UI | Execute grounded RAG retrieval with pre-egress PII redaction and citation output | Must | `BR-01` |
| `FR-02` | Chat UI / Ops | Escalate low-confidence or blocked sessions to HITL queue with full context event | Must | `BR-02`, `BR-03` |
| `FR-03` | Ops Console | Execute DSAR access/erasure workflows and audit retention purges across chat logs | Should | `BR-01` |
| `FR-04` | Ops Console | Toggle canary rollout percentage and instant kill-switch via feature flags | Could | `BR-02` |

## 5. Quantified Non-Functional Requirements (`NFR-xx`)
- `NFR-01`: Streaming TTFT `p95 <= 1.2s`; full agent turn `p95 <= 6.0s`; hard timeout `20s` with fallback response.
- `NFR-02`: Grounded RAG faithfulness `>= 95%` and critical hallucination rate `<= 1.0%` on a `120-case` Golden Eval Dataset.
- `NFR-03`: Per-session token cost ceiling <= $0.08 USD; max 4,096 input / 1,024 output tokens per turn; daily tenant budget alert at 80% and auto-throttle at 100% within <= 5s.
- `NFR-04`: `TLS 1.3` in transit, `AES-256` at rest; DSAR erasure SLA `<= 72h` (Decree 13) / `<= 30 days` (GDPR).
- `NFR-05`: Consumer lag `p95 <= 5s`; DLQ routing after `3` exponential retries (`1s -> 4s -> 16s`); kill-switch propagation `<= 60s`.
