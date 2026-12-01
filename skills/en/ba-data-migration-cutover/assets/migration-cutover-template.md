# DATA MIGRATION SPECIFICATION (DMS), RECONCILIATION & CUTOVER RUNBOOK

- **Project Name:** `<Legacy System -> Target System Migration>`
- **Version:** `v1.0 (Draft)`
- **Author (BA):** `<BA Name>`
- **Scheduled Cutover Window:** `<YYYY-MM-DD HH:MM – HH:MM UTC+07:00>` (`[TO BE CONFIRMED]`)

---

## 1. Migration Scope, Strategy & Load Order
- **Migration Approach:** `<Big-Bang Window / Phased Wave / Parallel Run>`
- **In-Scope Population (Target Live DB):** `<Active records + closed records within X months [TO BE CONFIRMED]>`
- **Out-of-Scope / Archive Population:** `<Historical records older than X months routed to Cold Archive>`
- **Entity Load Dependency Sequence:**
  1. `STEP-L1`: Reference & Lookup Master Tables
  2. `STEP-L2`: Customer / Party Master Entities
  3. `STEP-L3`: Accounts / Contracts & Financial Balances
  4. `STEP-L4`: Active Holds / Open In-Flight Items

---

## 2. Source-to-Target Data Mapping Specification (DMS — `MAP-xx`)

| Map ID | Source Table.Column (`Type`) | Target Table.Column (`Type & Constraint`) | Transformation / Enum Lookup Rule | Null & Dirty-Data Rule (`CLN-xx`) |
| :-: | :--- | :--- | :--- | :--- |
| `MAP-01` | `legacy_cust.cust_id` (`VARCHAR(12)`) | `customers.legacy_id` (`VARCHAR(12) UNIQUE NOT NULL`) | `TRIM(cust_id)`; generate target surrogate PK | Mandatory (`0` nulls allowed) |
| `MAP-02` | `legacy_acct.status_cd` (`CHAR(1)`) | `accounts.status` (`VARCHAR(16) NOT NULL`) | `'A'->'ACTIVE'`, `'F'->'FROZEN'`, `'C'->'CLOSED'` | Route unmapped draft codes per `CLN-01` |
| `MAP-03` | `legacy_acct.curr_bal` (`DECIMAL(18,2)`) | `accounts.ledger_balance` (`DECIMAL(18,2) NOT NULL`) | Direct fixed-point copy (`DECIMAL(18,2)`) | Abort batch if `NULL` (`CLN-02`) |

---

## 3. Data Cleansing, Default & Quarantine Rules (`CLN-xx`)
- **`CLN-01` (Dirty / Unmapped Legacy Statuses):** `<Quarantine rule for incomplete draft shells with 0.00 balance>`
- **`CLN-02` (Mandatory Financial & Unique PII Columns):** Never populate dummy constants into `UNIQUE` PII columns; mark missing KYC fields `NULL` with `reverify_required = TRUE` (`[TO BE CONFIRMED]` with Compliance).
- **`CLN-03` (Encoding & String Normalization):** Normalize legacy text encodings to `UTF-8 NFC` and trim trailing whitespace.

---

## 4. Pre/Post-ETL Reconciliation Checkpoints (`REC-xx`)

| Recon ID | Reconciliation Tier | Control Formula (`Source vs. Target`) | Variance Tolerance | Sign-Off Role |
| :-: | :--- | :--- | :---: | :--- |
| `REC-01` | Row Count Completeness | `COUNT(Legacy In-Scope) - COUNT(Approved Quarantine) = COUNT(Target Loaded)` | **`0` rows** | ITBA + Data Lead |
| `REC-02` | Financial Sum / Balance Control | `SUM(CAST(Legacy curr_bal AS DECIMAL(18,2))) = SUM(Target ledger_balance)` per currency/status | **`0.00`** | Finance / Chief Accountant |
| `REC-03` | Golden Sample Smoke Check | End-to-end UI/API check across `20+` stratified accounts (active, frozen, edge balances) | `100% PASS` | Business Ops + QA Lead |

---

## 5. Go-Live Cutover Runbook & Go/No-Go Gate

| Step | Window (`UTC+07:00`) | Cutover Activity | Owner | Exit Criterion |
| :-: | :---: | :--- | :--- | :--- |
| `CUT-01` | `00:00 – 00:20` | **Data Freeze:** Block external writes, pause batch/webhooks, drain queues, lock Legacy DB `READ ONLY`. | Infra Lead | `0` active legacy writes |
| `CUT-02` | `00:20 – 00:35` | **Pre-ETL Snapshot:** Capture frozen Legacy row count and financial sum baseline. | DBA + Finance | Baseline checksum signed |
| `CUT-03` | `00:35 – 02:30` | **ETL Load & Sequence Reset:** Run `STEP-L1..L4` ETL, reset sequences/indexes. | ETL Lead | Exit code `0` |
| `CUT-04` | `02:30 – 03:30` | **Reconciliation & Smoke Test:** Execute `REC-01..03` SQL and business smoke tests. | ITBA + QA + Finance | Count & `0.00` sum match |
| `CUT-05` | `03:30 – 03:45` | **Go / No-Go Gate (Point of No Return = `03:45`):** Formal sign-off by Business, Finance, and IT. | Cutover Lead | Signed `GO` or trigger Rollback |
| `CUT-06` | `03:45 – 04:30` | **Open Traffic & Hypercare:** Switch API Gateway/DNS to Target, lift freeze banner, monitor live TPS. | Infra + War Room | Live transactions healthy |

---

## 6. Rollback Triggers & Step-by-Step Backout Plan
- **Rollback Triggers (Before Point of No Return):**
  1. Any unexplained row count mismatch (`REC-01 <> 0`) or financial balance variance (`REC-02 <> 0.00`).
  2. Critical (`Sev-1`) smoke test failure or ETL overrun crossing the `03:45` Point of No Return.
- **Rollback Execution Steps (`RBK-01..03` — Reserved `45-minute` Buffer):**
  - `RBK-01`: Keep public channels in maintenance mode; isolate Target environment.
  - `RBK-02`: Keep/restore API Gateway & DNS routing to untouched Legacy DB and restore Legacy `READ WRITE` mode.
  - `RBK-03`: Re-enable Legacy background jobs, run Legacy smoke test, and lift maintenance banner.
- **Post-Point-of-No-Return Rule:** Once external live transactions settle on Target, full DB rollback to Legacy is prohibited; apply forward-fix or feature circuit-breaker containment.
