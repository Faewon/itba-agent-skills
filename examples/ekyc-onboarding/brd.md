# Business Requirements Document (BRD) — Digital Bank eKYC Onboarding

- **Version:** `v1.0 (Sign-Off)`
- **Domain:** Digital Banking eKYC Onboarding

## 1. Business Objectives
- `OBJ-01`: Reduce retail account onboarding turnaround time from 30 minutes at branch to `< 3 minutes` STP on mobile.

## 2. Scope (Channel Split)
- **Customer Mobile App:** Phone OTP verification, Chip ID OCR capture, Liveness check, application status tracking.
- **Ops Portal:** Case search by Full Name / Phone / National ID / Date Range, Maker–Checker (`Verify -> Approve/Reject`), standardized rejection codes, Audit Log.

## 3. Business Rules
| BR ID | Rule | Condition |
| :-: | :--- | :--- |
| `BR-01` | Minimum Age | Applicants must be `>= 18` years old on submission date. |
| `BR-02` | OTP Lockout | 3 consecutive failed OTP attempts trigger a 15-minute lockout. |
| `BR-03` | Maker–Checker | Ops staff who verifies (`Verify`) an escalated case cannot be the same user who approves (`Approve`). |

## 4. Functional Requirements (Function List)
| FR ID | Channel | Requirement | Priority | Linked BR |
| :-: | :---: | :--- | :---: | :---: |
| `FR-01` | App | Verify applicant phone number via 6-digit OTP | Must | `BR-02` |
| `FR-02` | App | Capture Chip ID OCR & Liveness and submit eKYC application | Must | `BR-01` |
| `FR-03` | Ops Portal | Verify and Approve/Reject escalated eKYC cases with Maker–Checker | Must | `BR-03` |

## 5. Quantified Non-Functional Requirements
- `NFR-01`: API p95 `< 1.0s` for reads, `< 3.0s` for OCR/Liveness verification.
- `NFR-02`: Sustain `>= 1,000 CCU` with `< 0.1%` error rate.
- `NFR-04`: Enforce `Idempotency Key` (24h TTL) on application submission API.
- `NFR-06`: TLS 1.3 in transit, AES-256 at rest for PII, immutable Audit Log.
