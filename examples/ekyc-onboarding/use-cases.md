# Use Case Specifications & User Stories — Digital Bank eKYC

## UC-01: Verify Phone Number via OTP
- **Linked Requirements:** `FR-01`, `BR-02`
- **Primary Actor:** Retail Applicant · **Secondary Actor:** SMS Gateway
- **Trigger:** Applicant taps "Send OTP".
- **Pre-Condition:** Valid unregistered mobile number entered.
- **Post-Condition:** Application moves from `Draft` to `PendingEKYC`.
- **Main Flow:** 1. Applicant requests OTP → 2. System sends 6-digit OTP (120s TTL) → 3. Applicant submits OTP → 4. System validates and advances to eKYC capture.
- **Exception Flow:** `3a.` 3 consecutive invalid OTPs → Lock 15 minutes (`BR-02`).

## UC-02: Submit eKYC Application (OCR & Liveness)
- **Linked Requirements:** `FR-02`, `BR-01`
- **Primary Actor:** Retail Applicant · **Secondary Actor:** eKYC / OCR Vendor
- **Trigger:** Applicant completes ID capture and taps "Submit".
- **Pre-Condition:** Application status is `PendingEKYC`.
- **Post-Condition:** Application enters `AutoApproved` or `PendingOpsReview`.

## UC-03: Ops Maker–Checker Verification & Approval
- **Linked Requirements:** `FR-03`, `BR-03`
- **Primary Actor:** Ops Verifier, Ops Approver
- **Trigger:** Escalated case opened in Ops Portal.
- **Pre-Condition:** Case status is `PendingOpsReview`; Approver ID != Verifier ID (`BR-03`).
- **Post-Condition:** Case moves to `Approved` (`Active`) or `Rejected` with standardized reason code and Audit Log entry.

## Linked User Stories
- `US-01` (`FR-01`, `BR-02`): Phone OTP verification with 120s expiry and 3-retry lockout.
- `US-02` (`FR-02`, `BR-01`): Chip ID OCR + Liveness submission with `Idempotency Key`.
- `US-03` (`FR-03`, `BR-03`): Ops Portal 4-eyes `Verify -> Approve/Reject` workflow.
