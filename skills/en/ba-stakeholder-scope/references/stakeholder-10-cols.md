# Reference: 10-Column Stakeholder Register & Power–Interest Matrix

## 1. Standard 10-Column Structure (`Stakeholder Register`)

| # | Column | Authoring Rule |
| :-: | :--- | :--- |
| 1 | **No.** | Sequential number (`1, 2, 3...`) |
| 2 | **Name** | Individual's full name. If unknown at discovery stage → mark `[TO BE CONFIRMED]` or leave blank |
| 3 | **Role** | Organizational title / project role (e.g., *Sponsor, Product Owner, Operations Officer, IT Lead*) |
| 4 | **Category** | `Key` / `Primary` / `Secondary` (or `Internal` / `External`) |
| 5 | **Needs / Expectations** | Core business goals, pain points, or success criteria |
| 6 | **Power** | `High` / `Medium` / `Low` |
| 7 | **Interest** | `High` / `Medium` / `Low` |
| 8 | **Engagement Strategy** | Quadrant-aligned approach; optionally note communication preferences (e.g., 1-page executive brief, interactive prototype demo) |
| 9 | **Frequency** | E.g., *Weekly*, *Bi-weekly*, *Milestone Review*, or **"As needed"** (for IT/Infrastructure) |
| 10 | **Strategy Owner** | **ONLY delivery team members** (`PM`, `BA`, `Tech Lead`). Never list client stakeholders here |

## 2. Four-Quadrant Engagement Playbook

| Quadrant | Typical Roles | Recommended Strategy | Pitfall to Avoid |
| :--- | :--- | :--- | :--- |
| **High Power – High Interest** | PO, Business Unit Head, Direct Sponsor | Frequent elicitation & demos; require explicit sign-off on scope/BR changes | Modifying scope or rules without formal approval |
| **High Power – Low Interest** | C-Level, Executive Sponsor | Concise bi-weekly executive summary; escalate only critical budget/policy blockers | Dragging them into screen-level UI debates |
| **Low Power – High Interest** | Ops Staff, Tellers, Customer Support | Deep-dive elicitation for real edge cases; align workflows before executive sign-off | Ignoring them, causing adoption resistance at Go-live |
| **Low Power – Low Interest** | Peripheral support units | Lightweight updates as needed | Completely forgetting them until they block rollout |

## 3. Scope Split Checklist (App vs. Ops Portal)
- [ ] External users (**Customer App / Web**) are clearly separated from internal staff (**Ops Portal / Admin**).
- [ ] Exception handling and manual approvals (*Verify → Approve*) are placed strictly inside **Ops Portal**.
- [ ] **Out-of-Scope** explicitly calls out adjacent features that stakeholders might otherwise assume are included in Phase 1.
