# Worked Example: Digital Bank eKYC Go-Live Readiness (`ORR-01`..`ORR-03`)

- **`ORR-01` (Canary & Kill-Switch):** Roll out via Feature Flag `ekyc_v2_enabled` (`5%` staff pilot Day 1 -> `25%` Day 3 -> `100%` Day 7); instant kill-switch if OCR timeout `> 3%`.
- **`ORR-02` (Role SOP & Training):** 40 Ops Verification officers complete 3-hour sandbox Maker-Checker SOP workshop (`100%` pass score).
- **`ORR-03` (14-Day Hypercare):** War-room staffed `08:00–22:00`, `P1` response `<= 15 min`, L1 Help Desk -> L2 App Support -> L3 Core Engineering.
