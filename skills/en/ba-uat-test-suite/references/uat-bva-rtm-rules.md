# Enterprise UAT Design Rules: 6-Category Coverage, BVA, RTM & Defect Governance

## 1. The 6-Category UAT Coverage Matrix

| Category | What It Proves | Mandatory Design Heuristic |
| :--- | :--- | :--- |
| **1. Happy Path** | Core business value works end-to-end | Verify UI confirmation + target state + downstream Core/Audit side-effects. |
| **2. Alternative Flow** | Valid non-default business branches reach success | E.g., grey-zone KYC score routed to Ops Portal -> approved by Checker; payment with promo code. |
| **3. Negative / Exception** | Invalid inputs & partner failures fail safely | Wrong OTP, expired token, `504` vendor timeout graceful fallback (`0` partial corrupt writes). |
| **4. Boundary Value (BVA)** | Off-by-one (`<` vs `<=`) bugs are caught | Always test exact boundary pairs: `(min - 1, min)` and `(max, max + 1)` on age, amount, length, retries. |
| **5. RBAC & SoD (4-Eyes)** | Access boundaries & internal fraud controls hold | Verify Viewer cannot mutate (`403`) and Maker cannot approve own initiated case (`403 ERR_SOD`). |
| **6. Concurrency / Idempotency** | Race conditions & double-taps cannot double-charge | Rapid double-tap or 2 simultaneous requests with identical `Idempotency-Key` / last inventory slot. |

---

## 2. Boundary Value Analysis (BVA) Cheat Sheet for Financial & Enterprise Rules

- **Age Rule (`>= 18` years on submission date `2026-06-01`):**
  - `DOB = 2008-06-02` (`17y 364d` → **Reject `422`**)
  - `DOB = 2008-06-01` (`18y 0d` → **Accept**)
- **Daily Transfer Limit (`10,000 VND .. 50,000,000 VND`):**
  - `9,999 VND` (**Reject**) · `10,000 VND` (**Accept**) · `50,000,000 VND` (**Accept**) · `50,000,001 VND` (**Reject** — also test cumulative multi-transfer sum crossing `50,000,000`!).
- **OTP Lockout (`Max 3 consecutive failures`):**
  - Fail #1 & Fail #2 (**Still allowed to retry**) · Fail #3 (**Immediate 15-min lockout**) · Attempt at `14m 50s` (**Still locked**) · Attempt at `15m 01s` (**Unlocked**).

---

## 3. UAT Defect Severity & Exit Criteria Thresholds

| Severity | Definition | Response / Fix SLA | UAT Go-Live Gate |
| :---: | :--- | :---: | :--- |
| **`Critical (Sev-1)`** | Financial loss/double-debit, PII leak, SoD bypass, core crash/stuck state | Fix `< 4 hours` | **Must be `0` open** |
| **`Major (Sev-2)`** | `Must-Have` `FR-xx` broken or wrong `BR-xx` logic with no acceptable workaround | Fix `< 24 hours` | **Must be `0` open** (unless signed Sponsor waiver) |
| **`Minor (Sev-3)`** | UI alignment, non-blocking copy/validation polish with easy workaround | Next patch / sprint | Allowed (`<= 5` documented in Known Issues) |
