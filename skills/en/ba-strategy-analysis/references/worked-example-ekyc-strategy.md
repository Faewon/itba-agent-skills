# Worked Example: Digital Bank eKYC — Strategy Analysis & Change Strategy

- **BACCM:** Need = 48h branch onboarding drop-off (62% abandonment); Change = shift to mobile eKYC + 4-eyes Ops Portal; Value = cut onboarding to < 5 min and reduce cost per account by 65%.
- **Root Cause (5 Whys):** High abandonment -> branch visit required -> manual ID photocopy check -> no automated OCR/Liveness integration -> legacy onboarding policy lacked remote KYC controls.
- **Transition Requirements (`TRN-01..02`):** Parallel branch+mobile run for 30 days; mandatory Ops 4-eyes compliance training for 40 verification officers before Go-Live.
