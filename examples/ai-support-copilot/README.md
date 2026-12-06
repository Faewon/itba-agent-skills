# Example Showcase: Enterprise AI Support Copilot (EN)

This showcase demonstrates an end-to-end **Input → Agent Skills → Audit-Ready Spec Suite** run for an enterprise AI Support Copilot with RAG citation contracts, prompt-injection guardrails, and Human-in-the-Loop (HITL) escalation.

## 1. Raw Stakeholder Input (Prompt)

> "We want to launch an internal & customer-facing AI Support Copilot that answers Tier-1 tickets using our Confluence/Zendesk knowledge base. Every answer must cite source documents, refuse prompt-injection or out-of-policy requests, stay under 2.5s p95 latency, and escalate low-confidence or refund/PII requests to a human agent. Produce the BRD, AI/LLM Agent spec with golden evals, Event-Driven Architecture, ERD, lifecycle state machine, and UAT suite."

## 2. How to Reproduce / Verify

```bash
# 1. Generate the domain-grounded blueprint
python3 scripts/itba.py blueprint "enterprise AI support copilot RAG HITL" -p "AI Support Copilot"

# 2. Score and audit the generated spec suite
python3 scripts/itba.py score examples/ai-support-copilot/
python3 scripts/itba.py audit examples/ai-support-copilot/

# 3. Export to an offline HTML portal or Jira/Linear backlog
python3 scripts/itba.py portal examples/ai-support-copilot/ -o /tmp/ai-copilot-portal.html
```

## 3. Generated Output Artifacts

| File | Producing Skill | Purpose |
|---|---|---|
| [brd.md](./brd.md) | `ba-brd-writer` | Traceable objectives, business rules, MoSCoW functional list, quantified NFRs |
| [ai-agent-spec.md](./ai-agent-spec.md) | `ba-ai-agent-requirements` | Golden eval dataset, hallucination/latency/cost SLOs, refusal & HITL guardrails |
| [event-architecture.md](./event-architecture.md) | `ba-event-architecture-spec` | Async domain events, AsyncAPI envelope, Outbox & DLQ replay rules |
| [erd.puml](./erd.puml) | `ba-erd-data-model` | 3NF Crow's Foot data model |
| [lifecycle.puml](./lifecycle.puml) | `ba-uml-state-activity` | Ticket & escalation state transitions |
| [privacy-compliance.md](./privacy-compliance.md) | `ba-compliance-privacy-spec` | PII inventory, retention & DSAR compliance |
| [release-readiness.md](./release-readiness.md) | `ba-release-readiness-training` | Go-Live ORR checklist & rollout plan |
| [use-cases.md](./use-cases.md) | `ba-usecase-spec` / `ba-uat-test-suite` | Detailed actor flows & embedded UAT test cases |
