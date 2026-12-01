# Worked Example: `SCR-03` eKYC Ops Verification Workbench Wireframe Notes

- **Screen ID:** `SCR-03` (`Ops Portal — Desktop 1200px`)
- **Linked Requirements:** `FR-03`, `BR-03` (Maker–Checker 4-Eyes), `API-03`
- **Interactive 5-State Walkthrough Plan for Stakeholder Demo:**
  1. **`success` (Populated):** Shows left-hand Chip ID + Liveness comparison card (`OCR 0.86`) and right-hand Verification form with `[Verify Case]` enabled for `ROLE_OPS_MAKER` and `[Approve]` disabled (grayed out).
  2. **`empty`:** Displays *"No escalated eKYC cases currently in queue"* with `[Refresh Queue]` action.
  3. **`loading`:** Displays skeleton blocks while fetching encrypted S3 KYC images via short-lived pre-signed URLs.
  4. **`error`:** Demonstrates `403 ERR_SOD_SELF_APPROVAL` banner when the verifying user tries to click `[Approve]` plus mandatory `Rejection Reason Code` inline validation.
  5. **`readonly`:** Displays post-approval locked audit snapshot showing `Verifier ID`, `Approver ID`, and `Approved Timestamp (UTC+07:00)` with zero editable inputs.
