# Agile User Story Backlog Template (INVEST + BDD Given/When/Then)

- **Epic:** Digital Account Onboarding (eKYC)
- **Sprint Readiness Gate:** Validated via `python3 ./scripts/validate_user_stories.py`

---

## US-01: Verify Applicant Mobile Number via 6-Digit OTP

- **Linked Requirements:** `FR-01` (Phone Registration), `BR-01` (OTP Retry & Lockout Policy), `NFR-07` (OTP Delivery <= 5s)
- **Channel / Persona:** Mobile App — Retail Applicant
- **Priority / Story Points:** Must Have · 3 SP
- **User Story:**
  > **As a** Retail Applicant, **I want** to verify my mobile phone number using a 6-digit OTP code, **so that** I can securely initiate my digital account application and prevent unauthorized impersonation.

### Acceptance Criteria (BDD `Given / When / Then`)
1. **AC-1 (Happy Path — Valid OTP Within TTL):**
   - **Given** the Retail Applicant enters a valid, unregistered 10-digit mobile number and receives a 6-digit OTP
   - **When** the applicant submits the matching 6-digit OTP within 120 seconds of issuance
   - **Then** the application status transitions from `Draft` to `PendingEKYC`, an audit event `OTP_VERIFIED` is recorded, and the app navigates to the ID Document Capture screen.
2. **AC-2 (Business Rule Boundary — 3 Consecutive Wrong Attempts `BR-01`):**
   - **Given** an active OTP verification session with 2 prior failed attempts
   - **When** the applicant submits an incorrect 6-digit OTP on the 3rd attempt
   - **Then** the system invalidates the active OTP, locks OTP requests for that phone number for 15 minutes, and displays `"Too many failed attempts. Please try again in 15 minutes."`
3. **AC-3 (Exception — Expired OTP Code):**
   - **Given** an OTP issued more than 120 seconds ago
   - **When** the applicant taps "Verify" with that code
   - **Then** the system rejects the submission with `"OTP has expired. Tap Resend to receive a new code."` and keeps the application in `Draft`.

### INVEST Check (`US-01`)
| I | N | V | E | S | T | Splitting / Readiness Note |
| :-: | :-: | :-: | :-: | :-: | :-: | :--- |
| Pass | Pass | Pass | Pass | Pass | Pass | Scoped strictly to Mobile App OTP verification; Ops manual review split into `US-02`. |

---

## US-02: Adjudicate Flagged eKYC Applications on Operations Portal

- **Linked Requirements:** `FR-04` (Manual eKYC Review), `BR-05` (Mandatory Rejection Reason), `NFR-09` (Immutable Audit Trail)
- **Channel / Persona:** Internal Operations Portal — Operations Verifier
- **Priority / Story Points:** Must Have · 5 SP
- **User Story:**
  > **As an** Operations Verifier, **I want** to inspect OCR/liveness confidence scores and approve or reject flagged eKYC applications with a standardized reason code, **so that** borderline applicants are onboarded accurately without breaching KYC compliance.

### Acceptance Criteria (BDD `Given / When / Then`)
1. **AC-1 (Happy Path — Approve Flagged Application):**
   - **Given** an Operations Verifier opens an application in `PendingOpsReview` status (`0.70 <= confidence_score < 0.90`)
   - **When** the verifier confirms ID portrait match and clicks "Approve"
   - **Then** the application transitions to `Approved`, an immutable audit record (`actor_id`, `timestamp`, `decision=APPROVED`) is persisted, and account provisioning is triggered.
2. **AC-2 (Validation Rule — Reject Requires Reason Code `BR-05`):**
   - **Given** an Operations Verifier is viewing an application in `PendingOpsReview`
   - **When** the verifier clicks "Reject" without selecting a standardized rejection reason code
   - **Then** the system blocks submission, highlights the reason dropdown, and displays `"Select a rejection reason before confirming."`
3. **AC-3 (Exception — Concurrent Claim Conflict):**
   - **Given** Application `#A-1042` is already locked by another Operations Verifier
   - **When** a second verifier attempts to submit an approval or rejection on `#A-1042`
   - **Then** the system returns HTTP `409 Conflict`, prevents overwriting the decision, and refreshes the queue status.

### INVEST Check (`US-02`)
| I | N | V | E | S | T | Splitting / Readiness Note |
| :-: | :-: | :-: | :-: | :-: | :-: | :--- |
| Pass | Pass | Pass | Pass | Pass | Pass | Separated from Customer App capture flow to preserve single-channel vertical slice sizing. |
