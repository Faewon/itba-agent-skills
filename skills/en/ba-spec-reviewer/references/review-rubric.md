# Reference: Self-Contained 16-Rule Specification Review Rubric (`REV-01`..`REV-16`)

## 1. Severity Definitions & Sign-Off Gate Verdict

| Severity | Definition | Concrete Examples |
| :---: | :--- | :--- |
| **Critical** | Blocks engineering implementation or introduces compliance, security, data-loss, or production failure risk | Missing `Idempotency-Key` on payment API; dead-end State Diagram; orphan Must-Have `FR-xx`; broken `BR-xx` link; unresolved `[TO BE CONFIRMED]` in sign-off baseline; missing PK/FK or financial audit trail |
| **Major** | Causes requirement ambiguity, sprint rework, architectural drift, or QA testability gaps | Unquantified NFR (*"fast, secure"*); `Trigger` confused with `Pre-Condition`; solid Sequence Flow crossing BPMN Pools; missing UI error/empty states or RBAC matrix; missing API error taxonomy |
| **Minor** | Editorial, numbering, metadata, or formatting inconsistency | Inconsistent branch numbering (`4a`/`5b`); missing document version/date header |

### Sign-Off Verdict Threshold
- **PASS:** `0 Critical` defects **AND** `<= 2 Major` defects (each `Major` must have a named owner and target resolution date).
- **FAIL (Rework Required):** `>= 1 Critical` defect **OR** `>= 3 Major` defects.

---

## 2. Self-Contained 16-Rule ITBA Quality Checklist (`REV-01` .. `REV-16`)

| Rule ID | Default Severity | Audit Dimension | Pass Requirement / What to Check |
| :---: | :---: | :--- | :--- |
| **`REV-01`** | **Critical** | **Requirements Traceability (`BR` ↔ `FR` ↔ `UC/US`)** | Every `Must-Have` `FR-xx` maps upstream to `BR-xx` and downstream to `>= 1` `UC-xx`, `US-xx`, or `SYS-xx`; zero orphan `FR-xx` or undefined `BR-xx` references. |
| **`REV-02`** | **Critical** | **Security, PII & Financial Integrity** | PII encrypted/masked in storage & logs; `Idempotency-Key` enforced on mutating/financial APIs; Maker–Checker dual control on privileged overrides; no KYC uploads over external chat apps. |
| **`REV-03`** | **Critical** | **Zero Open Sign-Off Confirmations** | Sign-off specifications contain `0` unresolved `[TO BE CONFIRMED]` / `[CẦN XÁC NHẬN]` markers. |
| **`REV-04`** | **Major** | **Quantified Non-Functional Requirements (`NFR-xx`)** | Latency (`p95`/`p99` ms), TPS throughput, availability SLA (`99.9%`), retention window, and rate-limit caps are numerically specified—zero vague adjectives (*"fast, scalable, smooth"*). |
| **`REV-05`** | **Major** | **Multi-Channel Scope Separation** | Customer-facing App/Web journeys and internal Operations/Admin Portal workflows are separated cleanly across screens, Use Cases, and User Stories. |
| **`REV-06`** | **Major** | **Stakeholder & RACI Governance** | Stakeholder matrix never assigns internal `Strategy Owner` or `Final Sign-Off Approver` roles to external retail customers or third-party vendors. |
| **`REV-07`** | **Major** | **Use Case Semantics (`UC-xx`)** | Clean separation of `Trigger` (event) vs `Pre-Condition` (state) and `Alternative Flow` (`4a` — succeeds) vs `Exception Flow` (`E1` — fails); valid `<<include>>` / `<<extend>>` arrows; zero `<<include>> Login`. |
| **`REV-08`** | **Major** | **Agile User Story & BDD (`US-xx`)** | Specific persona role (not generic *"As a user"*), INVEST vertical slicing (`<= 5` ACs), and `>= 2` observable `Given/When/Then` blocks covering happy, boundary, and error paths. |
| **`REV-09`** | **Critical** | **UML State Machine Completeness** | Single-object lifecycle per diagram; every state reachable from `[*]`, zero dead-end/trapped states without path to `[*]`, explicit timeout/cancel/reject transitions. |
| **`REV-10`** | **Major** | **UML Activity Control Flow** | Actor/System Swimlanes assigned, mutually exclusive decision guards labeled, parallel `fork`/`end fork` balanced, and retry loops bounded. |
| **`REV-11`** | **Major** | **BPMN 2.0 Structural Semantics** | Solid Sequence Flows never cross Pool boundaries (cross-Pool communication uses dashed Message Flows only); explicit Gateways and Timer/Error Boundary Events modeled. |
| **`REV-12`** | **Major** | **Ubiquitous Domain Glossary & OOA** | Entity and status names remain identical across BRD, SRS, ERD, and API specs (no synonym drift such as `Applicant` vs `Lead` vs `OnboardingUser`). |
| **`REV-13`** | **Critical** | **ERD & Data Dictionary Integrity** | Explicit PK/FK & uniqueness constraints, cardinalities matching `BR-xx`, PII sensitivity tags, mandatory audit columns (`created_at`, `updated_at`, `status`), and status enums matching State Diagrams. |
| **`REV-14`** | **Critical** | **API Contract & Sequence Diagram Completeness** | Explicit HTTP method/path, request/response field types & constraints, error code matrix (`400/401/403/404/409/422/429/5xx`), timeout/retry backoff, and Sequence Diagrams covering async webhook callbacks and failure branches. |
| **`REV-15`** | **Major** | **UI/UX Screen Spec & RBAC Matrix** | Field-level input masks/validations, all 5 UI states defined (*Loading, Empty, Populated, Validation Error, Permission Denied*), and explicit Role × Action RBAC matrix (`View / Create / Edit / Approve / Export`). |
| **`REV-16`** | **Critical** | **UAT Traceability & `TC-xx` Coverage** | Every `FR-xx` and critical `BR-xx` maps to `>= 1` executable `TC-xx` UAT test case covering positive, boundary, negative, and unauthorized-role scenarios (`--require-tc`). |

---

## 3. Automated Traceability CLI Commands

```bash
# Strict sign-off audit (fails on orphan FR, broken BR, or unresolved TBC markers)
python3 ./scripts/audit_spec_traceability.py path/to/spec-folder/

# Full release gate requiring UAT Test Case (TC-xx) coverage for every FR-xx
python3 ./scripts/audit_spec_traceability.py brd.md use-cases.md uat-test-suite.md --require-tc

# Early discovery / draft audit allowing open TBC markers
python3 ./scripts/audit_spec_traceability.py path/to/draft-specs/ --allow-tbc
```

---

## BABOK 7.2 Verification vs. 7.3 Validation, Traceability Types & Review Methods

### 1. Verification (`7.2` — "Built the Spec Right"): All 9 Quality Characteristics
Audit every requirement against all 9 BABOK v3 quality criteria:
1. **Atomic** (self-contained, single capability)
2. **Complete** (sufficient for next stage)
3. **Consistent** (zero contradictions across specs/models)
4. **Concise** (no extraneous fluff)
5. **Feasible** (achievable within budget/schedule/tech constraints)
6. **Unambiguous** (single objective interpretation)
7. **Testable** (verifiable pass/fail acceptance criteria)
8. **Prioritized** (ranked via MoSCoW / 8 BABOK bases)
9. **Understandable** (consistent domain Glossary terminology)

### 2. Validation (`7.3` — "Built the Right Spec")
- Confirm every requirement traces upward to validated Business Objectives (`OBJ-xx`) and delivers measurable business value within Solution Scope (flag gold-plating).

### 3. Four Official BABOK Traceability Relationships (`5.1`) & Five Review Types (`10.37`)
- **Relationships:** `Derive` (from higher need), `Depends` (necessity/effort), `Satisfy` (design fulfills req), `Validate` (test proves req).
- **Review Types (`10.37`):** Formal Inspection, Walkthrough, Single-Issue Review, Desk Check, Pass-Around.
