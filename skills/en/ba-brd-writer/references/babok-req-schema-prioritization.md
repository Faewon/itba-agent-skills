# Reference: BABOK v3 Requirements Classification Schema, 8 Prioritization Bases & 13 NFR Categories

## 1. 4-Tier BABOK Requirements Classification Schema (Section 2.3)
1. **Business Requirements (`OBJ-xx`):** High-level goals, objectives, and business outcomes explaining *why* the change exists.
2. **Stakeholder Requirements (`STK-xx`):** Needs of specific stakeholder groups bridging business goals and solution capabilities.
3. **Solution Requirements:**
   - **Functional (`FR-xx`):** Capabilities, behaviour, and information the solution manages (split Customer App vs. Ops Portal).
   - **Non-Functional (`NFR-xx`):** Quality-of-service conditions quantified across the **13 BABOK `10.30` categories**: Availability, Compatibility, Functionality, Maintainability, Performance, Portability, Reliability, Scalability, Security, Usability, Certification, Compliance, Localization.
4. **Transition Requirements (`TRN-xx`):** Temporary capabilities needed ONLY to transition from Current State to Future State (data conversion, parallel run, training, cutover continuity).

## 2. 8 Official BABOK Prioritization Bases (Task 5.3 & Technique 10.33)
Evaluate MoSCoW / Ranking / Timeboxing decisions across: **Benefit**, **Penalty** (cost of not doing), **Cost**, **Risk**, **Dependencies**, **Time Sensitivity**, **Stability**, and **Regulatory / Policy Compliance**.
