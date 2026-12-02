# Worked Example: Digital Bank eKYC — BA Planning & Governance Plan

- **Approach:** Hybrid (Predictive compliance/SRS/ERD gates + Adaptive 2-week UI/UX sprints).
- **Governance:** Product Owner approves BRD/UAT; Compliance Head holds regulatory veto; CCB convenes for any post-v1.0 change > 2 person-days.
- **Information Management:** Git-versioned Markdown + PlantUML/Draw.io repository (`ba-spec/`), 4-type RTM (`Derive/Depends/Satisfy/Validate`), reusable AML/eKYC rule catalog.
- **BA KPIs:** `100%` FR-to-TC traceability, `0` Critical review defects at Gate 6, `< 5%` requirement-driven rework in UAT.
