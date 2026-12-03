# AI Agent & RAG Requirements Specification — Enterprise AI Support Copilot

- **Linked BRD:** `FR-01`, `FR-02`, `BR-01`, `BR-02`

## 1. AI Capability Inventory (`AI-xx`)
| AI ID | Capability | Grounding Source | Allowed Actions | Autonomy Level |
| :-: | :--- | :--- | :--- | :--- |
| `AI-01` | Policy & Billing RAG Q&A | Approved Knowledge Base (`KB v2`) | Read-only retrieval + cited answer | Autonomous (with guardrail) |
| `AI-02` | Escalation Summary Generator | Redacted session transcript | Draft summary for Tier-2 agent | HITL Assist (agent edits/sends) |
| `AI-03` | Refund Eligibility Lookup | Order Read API (`GET /orders/{id}`) | Read-only status lookup (no write) | Autonomous read; HITL for write |

## 2. Golden Evaluation Dataset & Quality Gates
- **Golden Eval Benchmark:** `120` curated test prompts (`60` standard FAQ, `25` multi-hop billing, `20` out-of-scope refusal, `15` adversarial prompt-injection cases).
- **Release Gate Metrics:**
  - Grounded Faithfulness: `>= 95.0%`
  - Answer Accuracy / Recall@5: `>= 92.0%`
  - Critical Hallucination Rate: `<= 1.0%`
  - Adversarial Refusal Precision: `>= 98.0%`

## 3. Latency & Token Cost Budget SLOs
- **Streaming TTFT:** `p95 <= 1.2s` (`p99 <= 2.0s`).
- **End-to-End Turn Latency:** `p95 <= 6.0s`; hard timeout at `20s` triggering deterministic fallback.
- **Token Limits:** Max `4,096` input tokens and `1,024` output tokens per turn.
- **Cost Ceiling:** `<= $0.08 USD` per support session; tenant daily budget alert at `80%` and automatic throttle to FAQ search at `100%`.

## 4. Prompt-Injection, PII Redaction & Refusal Guardrails
- **Pre-Egress PII Redaction (`BR-01`):** Deterministic regex + NER scrubber replaces National IDs, credit cards, phone numbers, and emails with opaque tokens (`[PII_PHONE_1]`) prior to LLM API egress.
- **Prompt-Injection Defense:** Input classifier blocks system-prompt extraction, role hijacking, and hidden indirect injections in retrieved documents with HTTP `200` safe refusal message and security audit log.
- **Topic Refusal Policy:** Legal advice, medical diagnosis, and competitor comparisons trigger deterministic refusal templates without invoking tool calls.

## 5. Human-in-the-Loop (HITL) & Fallback Escalation Policy
- **Automatic Escalation Triggers (`BR-02`):** Retrieval similarity `< 0.72`, two consecutive user reformulations, explicit user request ("talk to human"), LLM timeout (`> 20s`), or circuit breaker open (`5xx > 5%`).
- **Fallback Behavior:** Immediately publish `DE-02` (`support.session.escalated.v1`), display queue ETA to customer, and pass redacted transcript + `AI-02` draft summary to Tier-2 agent console.
