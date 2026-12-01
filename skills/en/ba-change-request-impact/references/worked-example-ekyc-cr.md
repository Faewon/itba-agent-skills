# Worked Example: `CR-01` Add Foreigner Passport eKYC Onboarding Support

- **CR ID & Title:** `CR-01 — Expand Mobile eKYC Document Type to Foreign Passports`
- **Baseline Affected:** `BRD_ABC_EKYC v1.0`, `SRS_ABC_EKYC v1.0` (Currently In UAT — 10 days before Go-Live)
- **Requester & Driver:** Head of Expat Retail Banking (capture FDI payroll accounts; projected `+8,000` accounts/quarter)

---

## 1. As-Specified (Before) vs. Proposed (After) Comparison

| Baseline ID | As-Specified (`v1.0` Signed-Off) | Proposed Change (`CR-01`) |
| :---: | :--- | :--- |
| `BR-01` / `FR-02` | Only Vietnamese 12-digit Chip ID (`CCCD`) accepted; non-citizens routed to physical branch. | Accept ICAO-compliant Foreign `PASSPORT` + valid Vietnam Visa/TRC (`>= 6 months` validity) via mobile eKYC. |
| `SCR-02` | Single Chip ID capture frame (`^\d{12}$`). | Add Document Type selector (`CCCD` vs. `PASSPORT` `[A-Z0-9]{6,9}`) + secondary Visa/TRC upload step. |

---

## 2. 6-Layer Ripple-Effect Impact Assessment

| Layer | Impact Level | Concrete Technical & Operational Ripple Effects |
| :--- | :---: | :--- |
| **1. Business & Compliance (`BR-xx`)** | **HIGH** | Adds `BR-04` (FATCA/CRS tax-residency declaration mandatory) and `BR-05` (`100%` foreigner cases bypass STP → mandatory 4-eyes Compliance approval). |
| **2. Scope & BRD/SRS (`FR-xx`, BPMN)** | **HIGH** | Modifies `FR-02`, `SYS-02`; adds `FR-04` (Visa/TRC expiry tracking `CRON-03` alerting 30 days pre-expiry). |
| **3. UI Screens & RBAC (`SCR-xx`)** | **MEDIUM** | Updates `SCR-02` (App) + `SCR-03` (Ops Portal side-by-side Passport MRZ + Visa viewer); adds `ROLE_COMPLIANCE_APPROVER` to RBAC matrix. |
| **4. Database (`ERD`) & Migration** | **MEDIUM** | Expands `identity_document.doc_type` enum (`'PASSPORT'`, `'TRC'`); adds nullable `nationality_iso3 CHAR(3)` and `visa_expiry_date DATE` (`0` breaking impact on existing `CCCD` rows). |
| **5. API & External Partners (`API-xx`)** | **HIGH** | Current OCR vendor contract covers Vietnamese CCCD only; Passport MRZ endpoint (`POST /v2/ocr/passport`) requires commercial addendum + `8s` timeout tuning. |
| **6. QA/UAT (`TC-xx`) & Effort/Timeline** | **HIGH** | Adds `12` new UAT cases (`TC-09..20`) + `4` regression cases. **Effort:** `24 person-days` (`BA 3d, Mobile 6d, BE 7d, Ops FE 3d, QA 5d`). **Schedule Slip:** `+3 weeks` if forced into Release 1.0. |

---

## 3. Affected Artifact Version Bump Manifest (Upon Approval)
- `BRD_ABC_EKYC`: `v1.0 -> v1.1`
- `SRS_ABC_EKYC`: `v1.0 -> v1.1`
- `ERD_ABC_EKYC.puml`: `v1.0 -> v1.1`
- `UAT_Test_Suite.md`: `v1.0 -> v1.1`

---

## 4. BA Recommendation & CCB Decision
- **BA Recommendation:** **`DEFER` to Release 1.1 ( Go-Live + 4 weeks )** so Release 1.0 launches on `2026-06-14` without risking CCCD UAT stability or waiting on vendor contract procurement.
- **CCB Disposition (`Approve / Defer / Reject`):** **`DEFER` (Approved for Release 1.1 Sprint 1)** — Signed by Sponsor, Compliance Lead, and Delivery Director (`2026-06-05`).
