# Reference: INVEST Criteria, Story Splitting & Given/When/Then Guide

## 1. INVEST Quality Gate

| Letter | Criterion | Split / Fix Signal |
| :---: | :--- | :--- |
| **I** | Independent | Story cannot be demoed or tested without another unfinished story → decouple or re-slice vertically |
| **N** | Negotiable | Story hardcodes SQL column names or internal class names instead of observable user/business behavior → rewrite around outcome |
| **V** | Valuable | Missing clear `so that <measurable benefit>` for Customer, Business, or Operations → merge technical plumbing into a user-visible slice |
| **E** | Estimable | Unresolved business rules, unquantified limits, or `[TO BE CONFIRMED]` blockers → surface and resolve before Sprint Planning |
| **S** | Small | Spans multiple channels (Customer App + Admin/Ops Portal) or exceeds 5 ACs → split using the Vertical Slicing Heuristics below |
| **T** | Testable | Subjective adjectives (*fast, intuitive, seamless*) → replace with concrete `Given/When/Then` outcomes or explicit `NFR-xx` thresholds |

## 2. 5 Vertical Story-Splitting Heuristics (Never Split Horizontally by Frontend/Backend!)

1. **By Channel / Persona:** Split *Customer submits eKYC on Mobile App* (`US-01`) from *Operations Verifier reviews flagged eKYC on Ops Portal* (`US-02`).
2. **By Workflow Step:** Split *Initiate domestic transfer* from *Schedule recurring standing order*.
3. **By Business Rule / Variation:** Split *Auto-approve high-confidence OCR (`>= 0.90`)* from *Manual Maker–Checker escalation for VIP limits*.
4. **By Input Method / Happy vs. Convenience Path:** Deliver *Manual bank account entry* in Slice 1, then *Scan EMVCo VietQR* in Slice 2.
5. **By CRUD / Lifecycle Phase:** Separate *Create & Activate Virtual Card* from *Freeze / Set Spending Limits / Terminate Card*.

## 3. Worked BDD Example (`US-01`)

```markdown
## US-01: Verify Phone Number via OTP during eKYC Onboarding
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

## 4. Automated Backlog Validation Command

```bash
python3 ./scripts/validate_user_stories.py ./templates/user-story-backlog-template.md
```

---

## BABOK v3 Extensions: Backlog Management (BABOK 10.2) & Estimation (10.19)
- **Backlog Management (`10.2`):** Keep the product backlog deeply ordered (DEEP: Detailed appropriately, Estimated, Emergent, Prioritized); continuously refine top-of-backlog stories to Sprint-Ready status with BDD AC.
- **Estimation (`10.19`):** Use **Planning Poker (Fibonacci Story Points)** for relative agile sizing, **Three-Point PERT** (`(O + 4M + P) / 6`) for uncertainty ranges, or **Wideband Delphi / Parametric** estimation for release forecasting.
