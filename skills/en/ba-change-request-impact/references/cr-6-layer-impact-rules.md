# Change Request (`CR-xx`) Triage & 6-Layer Impact Assessment Framework

## 1. Triage Gate: Defect (`Bug`) vs. Change Request (`CR-xx`)

| Question | Classification | Governance Path |
| :--- | :---: | :--- |
| System behaves **differently** from what signed-off `BRD/SRS v1.0` explicitly specified | **Defect (`Bug`)** | Fix under sprint/UAT warranty (`0` CR billing). |
| Signed-off spec was silent on an edge case, or stakeholder now wants **different/additional** behavior | **Change Request (`CR-xx`)** | Run 6-Layer Impact Analysis → CCB (`Approve / Defer / Reject`). |
| Central Bank / Regulator issues a mandatory circular after baseline sign-off | **Regulatory `CR-xx` (`Must`)** | Fast-track CCB for timeline/resource trade-off (drop/defer `Could/Should` scope). |

---

## 2. Hidden Engineering Multipliers by Project Stage

The exact same requirement change costs **1x in Discovery**, **3–5x Mid-Sprint**, and **10–15x in UAT / Production**:

1. **Database Backfill Multiplier (Layer 4):** Adding a `NOT NULL` column (`passport_country`) when `500,000` rows already exist requires either a nullable migration + dual-read logic or an audited backfill rule.
2. **Mobile Backward-Compatibility Multiplier (Layer 5):** Unlike web SPAs, iOS/Android users on app version `v2.1` will still call your API for months—making a request field mandatory without `/v2/` endpoint versioning crashes older apps!
3. **State-Machine In-Flight Multiplier (Layer 2 & 4):** Removing or renaming a status (`PendingOpsReview`) breaks applications currently sitting in that state at deploy time.
4. **UAT Regression Multiplier (Layer 6):** Altering shared pricing, fee, or RBAC logic invalidates previously passed `TC-xx` scripts, requiring budgeted regression re-testing.
