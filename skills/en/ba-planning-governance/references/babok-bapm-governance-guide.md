# Reference: BABOK v3 Chapter 3 (BAPM) & 7.4 Requirements Architecture

## 1. Predictive vs. Adaptive vs. Hybrid BA Approach (3.1)
- **Predictive:** Formal upfront specs (BRD/SRS/ERD), formal CCB change control, best for regulated banking/core migrations.
- **Adaptive:** Iterative lightweight backlog (User Stories/BDD), continuous reprioritization, best for emerging SaaS products.
- **Hybrid:** Fixed regulatory/architecture guardrails (Predictive) paired with iterative UI/feature delivery (Adaptive).

## 2. Four Pillars of BA Governance (3.3)
1. Decision-Making Roles (who decides scope vs. architecture vs. compliance).
2. Change Control Process (thresholds triggering formal `CR-xx` impact assessment).
3. Prioritization Approach (MoSCoW <= 70% Must + value/risk/regulatory weighting).
4. Approval & Sign-Off Protocol (written sign-off, 48-hour review SLA, conflict escalation).

## 3. Information Management (3.4) & Requirements Architecture (7.4)
- **4 BABOK Traceability Relationships (5.1):** `Derive`, `Depends`, `Satisfy`, `Validate`.
- **Requirements Attributes:** `ID`, `Classification (Business/Stakeholder/FR/NFR/Transition)`, `Priority`, `Status`, `Owner`, `Risk`, `Version`.
- **Requirements Reuse (5.2):** Maintain a reusable library of regulatory rules (`BR-xx`), NFR templates, and domain data entities.
- **Viewpoints & Views (7.4):** Align Business, Process, Data, UI, Security, and Integration viewpoints so models never contradict.
