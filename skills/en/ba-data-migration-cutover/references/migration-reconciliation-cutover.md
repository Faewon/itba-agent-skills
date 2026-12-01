# Data Migration DMS, Zero-Variance Reconciliation & Cutover Runbook Rules

## 1. Choosing the Right Migration & Cutover Strategy

| Strategy | How It Works | Best Fit | Key BA Guardrail |
| :--- | :--- | :--- | :--- |
| **Big-Bang Cutover (Maintenance Window)** | Freeze legacy writes during a scheduled night/weekend window (`2–6h`), run full/delta ETL, reconcile `100%`, flip traffic to Target. | Core ledger, CASA accounts, ERP modules requiring strict atomic balance consistency (`0.00` split-brain tolerance). | Pre-stage static/historical data (`T-7 days`) so cutover night only migrates the `7-day` delta + live balances. |
| **Phased Cohort / Branch Wave** | Migrate pilot segment (`Internal Staff` -> `1 Branch` -> `10% Retail` -> `100%`) across multiple weekends. | Multi-tenant SaaS, regional branch rollouts, card portfolio upgrades with clean cohort boundaries. | Define cross-cohort transfer routing rules (when Migrated User A pays Unmigrated User B). |
| **Parallel Run / Shadow Read** | Legacy remains System of Record while events dual-write/CDC into Target; compare outputs daily before switching SoR. | Mission-critical clearing engines, risk scoring engines, regulatory reporting replacements. | Specify automated daily diff alerting and which system wins during shadow discrepancies. |

---

## 2. Source-to-Target Data Mapping Specification (DMS) Rules

A BA's DMS table must leave **zero guesswork** for ETL engineers:

1. **Explicit Type, Length & Character Set Check:** Legacy `VARCHAR(50)` Windows-1258/TCVN3 Vietnamese text migrating into UTF-8 `VARCHAR(50)` can overflow byte limits or corrupt diacritics—mandate Unicode NFC normalization.
2. **Complete Enum Domain Translation:** Map *every* distinct `SELECT DISTINCT status FROM legacy_table` value found in production profiling—not just the 3 values remembered from old docs (legacy tables frequently hide undead codes like `'99'`, `'X'`, or `''`).
3. **Safe Null & Dirty-Data Defaults (`CLN-xx`):**
   - **Financial columns (`balance`, `hold_amount`, `accrued_interest`):** `NULL` in legacy must be investigated pre-cutover; never silently coalesce `NULL` balances to `0.00` without Business + Finance sign-off.
   - **Unique Identifier columns (`national_id`, `tax_code`, `email`):** Never default missing values to `'N/A'` or `'000000000'`—use `NULL` (where SQL allows multiple `NULL`s in a `UNIQUE` index) plus `rekyc_required = TRUE`, or generate a traceable surrogate key `LEGACY_MISSING_<cif_id>`.
4. **Legacy Cross-Reference Audit Column:** Always persist `legacy_record_id` and `migrated_batch_id` on Target tables so post-go-live support and auditors can trace any Target account back to its exact Legacy origin.

---

## 3. Three-Tier ETL Reconciliation Framework (`REC-xx`)

Cutover CANNOT proceed to `GO` unless all three tiers pass automatically inside the maintenance window:

- **Tier 1 — Record Completeness Equation:**
  $$\text{Legacy Total} - \text{Out-of-Scope Archived} = \text{Target Loaded} + \text{Approved Quarantine}$$
  Unexplained dropped or duplicated row count must equal **`0`**.
- **Tier 2 — Financial Control Totals (`0.00` Tolerance):**
  Compare `Legacy Pre-ETL Frozen Snapshot` against `Target Post-ETL Commit` segmented by `(currency, product_type, status)`:
  - `SUM(ledger_balance)` variance = **`0.00`**
  - `SUM(available_balance)` variance = **`0.00`**
  - `SUM(blocked_hold_amount)` variance = **`0.00`**
  - `SUM(unposted_accrued_interest)` variance = **`0.00`**
- **Tier 3 — Functional Smoke & Boundary Sample (`20–50` Golden Accounts):**
  Verify login, balance display, hold enforcement, statement history, and new-sequence ID creation on curated test/golden accounts before opening external firewalls.

---

## 4. Cutover Runbook & Point of No Return (PoNR) Governance

1. **Data Freeze Integrity:** Freezing the mobile UI alone is insufficient! You must also pause cron jobs, scheduled standing orders, partner webhook consumers, and internal Ops batch uploaders, then verify `0` active write sessions in the Legacy DB.
2. **Hard Point of No Return (PoNR):**
   - **Before PoNR** (Legacy DB is untouched & frozen; zero live customer transactions have settled on Target): **Clean Rollback** takes `15–30 minutes` by reverting API Gateway / DNS routes back to Legacy and unfreezing channels.
   - **After PoNR** (External channels opened and real customer money transfers/withdrawals have executed on Target): **Never blindly switch back to Legacy**—doing so erases post-go-live financial transactions! Post-PoNR recovery requires emergency hotfix forward or controlled delta-reverse accounting.
3. **Dress Rehearsal Exit Gate:** Require `>= 2` rehearsals on masked production-sized data demonstrating ETL + Reconciliation completes within `<= 65%` of the scheduled maintenance window.
