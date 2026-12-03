# Release Readiness (ORR), SOP & Hypercare Plan — Enterprise AI Support Copilot

- **Linked Requirements:** `FR-04`, `NFR-05`, `OBJ-01`, `OBJ-02`

## 1. Operational Readiness Review Checklist (`ORR-xx`)
| ORR ID | Readiness Gate | Verification Evidence | Owner | Status |
| :-: | :--- | :--- | :--- | :---: |
| `ORR-01` | Golden Eval Dataset (`120` cases) passes Faithfulness `>= 95%` & Hallucination `<= 1.0%` | CI Eval Report | AI Lead | Ready |
| `ORR-02` | Pre-egress PII redaction & prompt-injection red-team pass (`>= 98%` block) | Security Sign-Off | AppSec Lead | Ready |
| `ORR-03` | Kafka DLQ replay & kill-switch drill completed in staging (`<= 60s` disable) | Game-Day Log | SRE Lead | Ready |
| `ORR-04` | Tier-1/Tier-2 Support SOPs published & `100%` agents trained on HITL console | LMS Attendance | Support Ops | Ready |

## 2. Phased Rollout, Canary & Feature Flag Kill-Switch (`FR-04`)
- **Stage 1 (Internal Dogfood — Days 1–3):** `100%` internal employees via feature flag `copilot.rag.enabled`.
- **Stage 2 (Canary — Days 4–7):** `10%` external traffic; auto-rollback if `5xx > 1%`, TTFT `p95 > 2.0s`, or hallucination flag rate `> 2%` for `3` consecutive minutes.
- **Stage 3 (Progressive GA — Days 8–14):** Ramp `25% -> 50% -> 100%`.
- **Emergency Kill-Switch:** Ops Console toggle flips `copilot.rag.enabled=false` within `<= 60s` without code redeploy, seamlessly routing all chats to standard human support queue.

## 3. Role-Based SOP & End-User Training Enablement
- **Tier-2 Support Agents:** 60-minute hands-on training + quick-reference SOP covering HITL handoff review, flagging hallucinated drafts, and escalating safety incidents.
- **Privacy & Compliance Ops:** SOP for executing `FR-03` DSAR requests within `<= 72h` and auditing weekly erasure proofs.

## 4. Hypercare War-Room & L1/L2/L3 Support Escalation SLA
- **Duration:** `14 calendar days` post-GA with daily `09:00 UTC` war-room triage.
- **Escalation Matrix:**
  - **L1 (Support Desk):** Triage customer reports & verify kill-switch status — Ack `<= 15 min`.
  - **L2 (Platform SRE / AI Ops):** Investigate Kafka DLQ spikes, latency degradation, or guardrail false positives — Ack `<= 30 min`, Mitigate `<= 2h`.
  - **L3 (Core Engineering / AppSec):** Patch prompt-injection bypass or PII redaction defects — Ack `<= 15 min` (P0), Hotfix/Rollback `<= 1h`.

## 5. Go/No-Go Decision & Sign-Off
| Role | Approver | Gate Scope | Decision |
| :--- | :--- | :--- | :---: |
| Executive Sponsor | VP Customer Operations | `OBJ-01` / `OBJ-02` & Training | Approved |
| Tech / SRE Lead | Principal Platform Engineer | `ORR-03`, Latency, Kill-Switch | Approved |
| Data Protection Officer | DPO / Legal Counsel | `DPIA-01`, `DPIA-02`, DSAR SLA | Approved |
