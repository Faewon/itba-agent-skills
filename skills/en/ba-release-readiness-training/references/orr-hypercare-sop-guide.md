# Reference: Operational Readiness Review (ORR), SOP & Hypercare Guide

## 1. Go/No-Go ORR Pillars
- **Technical Readiness:** Dashboards, error-rate alerts, on-call rotation, backup/restore drill, and verified Feature Flag kill-switch.
- **Operational Readiness:** Role-based SOPs published, L1 Help Desk & Ops Portal staff trained (`100%` completion), and L1 -> L2 -> L3 escalation paths tested.
- **Rollout Discipline:** Progressive Canary (`5%` internal pilot -> `25%` cohort -> `100%` GA) with automatic rollback if `5xx > 1%` or latency `p95 > 2x` baseline.
