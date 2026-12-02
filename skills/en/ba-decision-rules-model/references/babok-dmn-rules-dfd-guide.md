# Reference: BABOK v3 Business Rules (10.9), DMN (10.17), Concept Model (10.11) & DFD (10.13)

1. **Definitional vs. Behavioural Rules (`10.9`):**
   - *Definitional:* Defines domain terms/classifications (e.g., "Applicant Age = full calendar years between DOB and Submission Date").
   - *Behavioural:* Constrains operational behaviour (e.g., "An applicant with Age < 18 must be rejected").
2. **DMN Hit Policies (`10.17`):**
   - `Unique (U)`: Conditions are mutually exclusive; at most 1 row matches (strictest & preferred).
   - `First (F)`: Rows evaluated top-to-bottom; first matching row wins.
   - `Priority (P)` / `Collect (C)`: Multiple rows may match; resolved by output priority or aggregation.
3. **DFD Balancing Rules (`10.13`):** Every Data Flow must connect to at least one **Process** (never External->External or Data Store->Data Store directly).
