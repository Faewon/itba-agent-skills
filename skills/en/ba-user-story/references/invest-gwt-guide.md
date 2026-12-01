# Reference: INVEST Criteria & Given/When/Then Guide

## 1. INVEST Quality Gate

| Letter | Criterion | Split / Fix Signal |
| :---: | :--- | :--- |
| **I** | Independent | Story cannot be tested without another unfinished story → decouple or clarify dependency |
| **N** | Negotiable | Story dictates low-level DB columns instead of user outcome → refocus on behavior |
| **V** | Valuable | No clear `so that` benefit for Customer or Ops → merge into a value-delivering slice |
| **E** | Estimable | Ambiguous rules or `[TO BE CONFIRMED]` blockers → resolve before sprint planning |
| **S** | Small | Spans App + Ops Portal or has >5 ACs → split by workflow step or channel |
| **T** | Testable | Vague words (*fast, clean, easy*) → replace with observable `Given/When/Then` outcomes |

## 2. Worked Example (`US-01`)

```markdown
### US-01: Verify Phone Number via OTP during eKYC Onboarding
- **Linked Requirements:** `FR-01`, `BR-01`, `NFR-07`
- **Story:** As a **Retail Applicant**, I want to verify my mobile number via a 6-digit OTP, so that I can securely start my online account application.

**Acceptance Criteria:**
1. **AC-1 (Happy Path):**
   - **Given** the applicant enters an unregistered valid mobile number
   - **When** they tap "Send OTP" and enter the correct 6-digit code within 120 seconds
   - **Then** the application transitions from `Draft` to `PendingEKYC` and advances to ID capture.
2. **AC-2 (Wrong OTP & Retry Limit):**
   - **Given** an active OTP session
   - **When** the applicant enters an incorrect OTP 3 consecutive times
   - **Then** the system locks OTP verification for 15 minutes and displays `"Too many failed attempts. Try again in 15 minutes."`
3. **AC-3 (Expired OTP):**
   - **Given** an OTP older than 120 seconds
   - **When** the applicant submits it
   - **Then** the system rejects the code and prompts the user to request a new OTP.
```
