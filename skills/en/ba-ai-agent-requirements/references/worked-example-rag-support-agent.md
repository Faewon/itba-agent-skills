# Worked Example: Banking Customer Support RAG Copilot (`AI-01`..`AI-03`)

- **`AI-01` (Grounded Policy Q&A):** Answer retail banking fee/card questions strictly from the approved Policy KB refreshed within `15 min`, citing document title + section ID.
- **`AI-02` (Prompt-Injection & Refusal Guardrail):** Block jailbreak/system-prompt extraction attempts (`>= 99%` on 50-case red-team set) and refuse investment/legal advice outside policy scope.
- **`AI-03` (HITL Escalation):** Escalate to live Ops agent within `< 5s` whenever retrieval confidence `< 0.72`, sentiment is high-risk, or customer requests card dispute/wire reversal.
- **SLOs:** Faithfulness `>= 96%`, Hallucination `<= 1.5%`, `p95 latency <= 2.8s`, blended token cost `<= $0.012/query`, PII masked via regex/NER before model egress.
