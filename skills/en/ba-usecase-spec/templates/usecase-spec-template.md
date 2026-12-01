# Use Case Specification Template (13-Field Standard)

## UC-01: Execute Domestic Instant Fund Transfer

| # | Specification Field | Value / Detail |
| :-: | :--- | :--- |
| 1 | **Use Case ID** | `UC-01` |
| 2 | **Use Case Name** | Execute Domestic Instant Fund Transfer |
| 3 | **Priority & Frequency** | Must Have · High frequency (~50,000 transactions/day) |
| 4 | **Linked Requirements** | `FR-01` (Instant Transfer), `BR-01` (Daily Limit), `BR-02` (OTP Step-Up), `NFR-04` (Idempotency) |
| 5 | **Brief Description** | Allows an authenticated retail customer to transfer VND instantly to an external bank account via account number or VietQR scan with step-up OTP verification. |
| 6 | **Primary Actor** | Retail Banking Customer (Mobile App) |
| 7 | **Secondary Actor(s)** | Interbank Clearing Switch (NAPAS), OTP / SmartOTP Service |
| 8 | **Trigger** | Customer taps **"Transfer Money"** on the Mobile Banking home screen *(initiating event — never a prior state)*. |
| 9 | **Pre-Condition** | 1. Customer is authenticated (`Active` session — never modeled as `<<include>> Login`).<br>2. Source checking account status is `Active` and not frozen.<br>3. SmartOTP / SMS OTP channel is registered. |
| 10 | **Post-Condition** | **Success Guarantee:** Source account debited, clearing reference recorded, ledger & immutable audit log persisted, push receipt delivered.<br>**Minimal Guarantee (Failure):** Zero partial debit; idempotency token prevents duplicate charge; error logged with correlation ID. |

### 11. Main Flow (Happy Path)
1. **Primary Actor** opens the transfer form and selects a beneficiary bank and enters the beneficiary account number.
2. **System** queries the Interbank Clearing Switch (`Secondary Actor`) to resolve and display the beneficiary's masked legal name.
3. **Primary Actor** enters the transfer amount (`10,000 VND <= amount <= 100,000,000 VND`) and an optional remark, then taps **"Continue"**.
4. **System** validates account balance, per-transaction/daily limits (`BR-01`), and displays the confirmation summary screen (amount, `0 VND` fee, beneficiary name).
5. **Primary Actor** taps **"Confirm"** and submits the 6-digit SmartOTP (`BR-02`).
6. **System** verifies the OTP, submits an idempotent settlement request (`NFR-04`) to the Interbank Clearing Switch, debits the source account, transitions the transfer order to `Completed`, and displays the digital receipt.

### 12. Alternative Flows (Valid Non-Default Paths — Still Succeed)
- **1a. Populate Beneficiary via VietQR Scan:**
  1. At Step 1, **Primary Actor** taps **"Scan VietQR"** and scans a valid EMVCo QR code.
  2. **System** parses beneficiary bank, account number, and pre-filled amount (if dynamic QR).
  3. Flow rejoins **Main Flow at Step 2** (if static QR) or **Step 4** (if dynamic QR with amount).
- **4a. Save Beneficiary to Favorites Before Confirming:**
  1. At Step 4, **Primary Actor** toggles **"Save to Trusted Beneficiaries"** and enters a nickname.
  2. **System** queues the beneficiary record to be persisted upon successful completion at Step 6, then continues **Main Flow at Step 5**.

### 13. Exception Flows (Error / Failure Paths — Do Not Reach Success Post-Condition)
- **E1 (at Step 2) — Beneficiary Account Not Found or Clearing Timeout:**
  1. Interbank Clearing Switch returns `ACCOUNT_NOT_FOUND` or times out (`> 5s`).
  2. **System** displays inline error `"Unable to verify beneficiary account. Please check the account number or try again."` and disables **"Continue"**; Use Case remains at Step 1.
- **E2 (at Step 4) — Insufficient Balance or Daily Limit Exceeded (`BR-01`):**
  1. Transfer amount exceeds available balance or remaining daily quota.
  2. **System** highlights the amount field with `"Insufficient available balance"` or `"Amount exceeds remaining daily limit"` and blocks progression to Step 5.
- **E3 (at Step 6) — Invalid OTP / Max Retries Reached (`BR-02`):**
  1. **System** rejects invalid OTP; after 3 consecutive failures, **System** locks transfer authorization for 15 minutes, cancels the pending transfer draft, writes a security audit event, and terminates the Use Case.
