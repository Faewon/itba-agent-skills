# Worked Example: Legacy Core CASA Account & Balance Migration + Go-Live Cutover Runbook

- **Project Name:** Retail CASA Ledger Modernization (`Legacy Core v4` -> `NextGen Core v9`)
- **Version:** `v1.0 (Sign-Off Baseline)`
- **Author (BA):** Principal Core Banking ITBA
- **Target Cutover Window:** `Sunday, 2026-06-14 00:00 – 05:00 UTC+07:00` (`300 minutes`)

---

## 1. Migration Scope, Strategy & Load Sequence
- **Cutover Strategy:** Pre-staged historical load (`T-7 days`) + **Big-Bang Delta & Balance Cutover** during a 5-hour Sunday maintenance window.
- **In-Scope Population (`Target Live OLTP`):**
  - All Retail CIFs (`cust_type = 'IND'`) linked to at least one `ACTIVE`, `DORMANT`, or `FROZEN` CASA account (`~1,240,000` accounts).
  - Closed CASA accounts (`status = 'C'`) closed on or after `2024-06-01` (24-month regulatory lookup window, `~185,000` accounts).
- **Out-of-Scope Population (`Cold Archive Only`):**
  - Accounts closed prior to `2024-06-01` with `0.00` balance (migrated asynchronously to `dwh_cold_archive.legacy_casa`, excluded from `NextGen Core v9`).
- **Foreign-Key Load Dependency Order:**
  1. `STEP-L1`: Branch & Product GL Mapping Reference Tables (`ref_branch`, `ref_product_gl`).
  2. `STEP-L2`: Deduplicated Retail Customer Master (`cif_customers`).
  3. `STEP-L3`: CASA Accounts & Principal/Accrued Balances (`casa_accounts`).
  4. `STEP-L4`: Active Judicial/Credit Hold Locks (`casa_account_holds`).

---

## 2. Source-to-Target Data Mapping Specification (DMS — `MAP-xx`)

| Map ID | Source Table.Column (`Type`) | Target Table.Column (`Type & Constraint`) | Transformation & Enum Lookup Rule | Null / Dirty-Data Rule (`CLN-xx`) |
| :-: | :--- | :--- | :--- | :--- |
| `MAP-01` | `TBL_CIF.CIF_NO` (`CHAR(10)`) | `cif_customers.legacy_cif_no` (`VARCHAR(12) UNIQUE NOT NULL`) | `TRIM(CIF_NO)`; generate UUIDv7 for `cif_customers.customer_id` PK. | Mandatory PK in source (`0` nulls verified). |
| `MAP-02` | `TBL_CIF.ID_NUM` (`VARCHAR(20)`) | `cif_customers.national_id` (`VARCHAR(20) UNIQUE NULL`) | Strip spaces/hyphens; keep 12-digit CCCD or 9-digit legacy CMND as-is. | See `CLN-01`: If duplicate across 2 CIFs, merge to surviving CIF; if blank, set `NULL` + `rekyc_lock = TRUE`. |
| `MAP-03` | `TBL_AC.ACCT_NO` (`CHAR(14)`) | `casa_accounts.account_no` (`VARCHAR(14) UNIQUE NOT NULL`) | Preserve exact 14-digit account number so customer QR/IBAN stays unchanged. | Mandatory (`0` nulls). Reset sequence `seq_acct_no` above max legacy range. |
| `MAP-04` | `TBL_AC.STAT_CD` (`CHAR(1)`) | `casa_accounts.status` (`VARCHAR(16) NOT NULL`) | `'A'->'ACTIVE'`, `'D'->'DORMANT'`, `'F'->'FROZEN'`, `'C'->'CLOSED'`. | See `CLN-02`: Legacy code `'9'` (unfunded draft) with `0` balance excluded to archive. |
| `MAP-05` | `TBL_AC.CUR_BAL` (`NUMBER(18,2)`) | `casa_accounts.ledger_balance` (`DECIMAL(18,2) NOT NULL`) | Direct fixed-point copy (`CAST(CUR_BAL AS DECIMAL(18,2))`), no rounding alteration. | Reject ETL batch immediately if any in-scope row has `CUR_BAL IS NULL`. |
| `MAP-06` | `TBL_AC.HOLD_AMT` (`NUMBER(18,2)`) | `casa_accounts.hold_amount` (`DECIMAL(18,2) NOT NULL`) | `COALESCE(CAST(HOLD_AMT AS DECIMAL(18,2)), 0.00)`; derive `available_balance = ledger_balance - hold_amount`. | Flag `CLN-03` if `HOLD_AMT < 0` (remediate pre-cutover). |
| `MAP-07` | `TBL_AC.ACCR_INT` (`NUMBER(18,4)`) | `casa_accounts.accrued_interest` (`DECIMAL(18,4) NOT NULL`) | Preserve 4-decimal daily accrual precision until month-end capitalization. | Default `0.0000` only when `ACCR_INT IS NULL` AND `CUR_BAL = 0.00`. |

---

## 3. Data Cleansing & Quarantine Rules (`CLN-xx`)
- **`CLN-01` (Duplicate National ID Across Multiple Legacy CIFs):** Pre-cutover Ops campaign merges duplicate CIFs (`1,140` pairs remediated by `T-3`). Any remaining unresolved collision keeps primary active CIF `national_id` and sets secondary CIF `national_id = NULL`, `legacy_id_raw = ID_NUM`, `rekyc_lock = TRUE` (blocks outbound debit until branch verification; preserves full balance).
- **`CLN-02` (Legacy Status `'9'` Unfunded Shell Accounts):** `4,812` shell drafts with `CUR_BAL = 0.00` and zero historical postings are routed to `etl_quarantine_archive` with sign-off from Retail Ops.
- **`CLN-03` (Corrupt Vietnamese Diacritics in Customer Name):** Convert legacy TCVN3 strings via deterministic lookup converter to UTF-8 NFC uppercase (`NGUYỄN VĂN A`).

---

## 4. Pre/Post-ETL Automated Reconciliation Checkpoints (`REC-xx`)

| Recon ID | Checkpoint Name | Exact Reconciliation Equation | Pass Threshold / Tolerance | Sign-Off Owner |
| :-: | :--- | :--- | :---: | :--- |
| `REC-01` | Account Row Count Completeness | `COUNT(Legacy In-Scope TBL_AC) - COUNT(CLN-02 Quarantine) = COUNT(Target casa_accounts)` grouped by `status` & `currency`. | **`0` rows** variance | Lead ITBA + ETL Lead |
| `REC-02` | Principal & Hold Financial Sum | `SUM(Legacy CUR_BAL) = SUM(Target ledger_balance)` AND `SUM(Legacy HOLD_AMT) = SUM(Target hold_amount)` per `(currency, product_code)`. | **`0.00`** financial variance | Chief Accountant (Finance) |
| `REC-03` | Accrued Interest Control Total | `SUM(Legacy ACCR_INT) = SUM(Target accrued_interest)` cast as `DECIMAL(18,4)` per `currency`. | **`0.0000`** financial variance | Finance + Treasury Ops |
| `REC-04` | Golden Account Functional Smoke | Execute balance inquiry, hold block check, and internal 1,000 VND test transfer (reversed) on `30` stratified accounts. | `30 / 30 PASS` | Retail Ops Lead + QA Lead |

---

## 5. Minute-by-Minute Go-Live Cutover & Rollback Runbook (`UTC+07:00`)

| Step | Window (`UTC+07:00`) | Action Description | Owner | Verification Criterion |
| :-: | :---: | :--- | :--- | :--- |
| `CUT-01` | `00:00 – 00:20` | **Data Freeze:** Enable maintenance banner on Mobile/Web, pause Napas inbound/outbound switches, stop cron jobs, drain Kafka queues, set Legacy DB to `READ ONLY`. | Infra & Integration Lead | `0` active write sessions; queue lag = `0`. |
| `CUT-02` | `00:20 – 00:35` | **Pre-ETL Baseline Snapshot:** Run Legacy EOD interest accrual & capture frozen control totals (`REC-01..03` source side). | Core DBA + Finance | Signed baseline checksum report published. |
| `CUT-03` | `00:35 – 02:35` | **Delta ETL Execution:** Run `STEP-L1..L4` ETL pipelines (rehearsed runtime: `94 min`), reset sequences, rebuild indexes. | Data Migration Lead | All ETL jobs exit `0`; `0` unexpected quarantine rows. |
| `CUT-04` | `02:35 – 03:20` | **Post-ETL Reconciliation:** Execute automated SQL comparison (`REC-01`, `REC-02`, `REC-03`) against `CUT-02` baseline. | ITBA + Chief Accountant | Row variance = `0`; Balance & Interest variance = `0.00`. |
| `CUT-05` | `03:20 – 03:50` | **Internal Smoke UAT (`REC-04`):** Internal whitelist smoke tests across Mobile App, Ops Portal, and GL Inquiry. | QA Lead + Retail Ops | `30/30` golden scenarios pass; `0` Sev-1/Sev-2 defects. |
| `CUT-06` | `03:50 – 04:05` | **Formal Go / No-Go Gate (Point of No Return = `04:05`):** War-room vote by Sponsor, Chief Accountant, Risk, and CIO. | Cutover Commander | Written `GO` unlocks `CUT-07`; `NO-GO` triggers Rollback `RBK-01..04`. |
| `CUT-07` | `04:05 – 05:00` | **Traffic Release & Hypercare Start:** Repoint API Gateway to `NextGen Core v9`, re-enable Napas 24/7 switches, lift maintenance banner, monitor first 500 live transactions. | Infra + War Room | Live TPS healthy, error rate `< 0.1%`. |

---

## 6. Explicit Rollback Triggers & Backout Procedure (`RBK-xx`)
- **Mandatory `NO-GO` / Rollback Triggers (Evaluated at or before `04:05 UTC+07:00` PoNR):**
  1. Unresolved financial variance `<> 0.00` in `REC-02` or `REC-03` at `03:50`.
  2. ETL failure or target DB corruption pushing projected completion past `04:05`.
  3. Any `Critical (Sev-1)` smoke defect causing wrong balance display, bypassed hold lock, or failed authentication.
- **Step-by-Step Rollback Execution (`04:05 – 04:45 UTC+07:00`, `40 min` reserved buffer):**
  - `RBK-01` (`04:05–04:15`): Keep external traffic blocked; isolate `NextGen Core v9` cluster for forensic review.
  - `RBK-02` (`04:15–04:25`): Keep API Gateway & Napas switch pointed to untouched `Legacy Core v4` and switch Legacy DB from `READ ONLY` back to `READ WRITE`.
  - `RBK-03` (`04:25–04:40`): Restart Legacy cron jobs and execute 10-case Legacy smoke verification.
  - `RBK-04` (`04:40–04:50`): Remove maintenance banner; Legacy resumes normal Sunday service with zero data loss.
- **Post-PoNR Containment Rule (`> 04:05` after public traffic opens):** Once live customer transactions commit on `NextGen Core v9`, full DB rollback to Legacy is **prohibited**; incidents follow Sev-1 forward-fix or circuit-breaker throttling on affected sub-features.
