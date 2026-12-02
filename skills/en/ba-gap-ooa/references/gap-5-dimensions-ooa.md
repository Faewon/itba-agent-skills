# Reference: 5-Dimension GAP Analysis & OOA Filtering Rules

## 1. The 5 GAP Analysis Dimensions

| # | Dimension | What to Compare (As-Is vs. To-Be) | Common Blind Spot |
| :-: | :--- | :--- | :--- |
| 1 | **Process** | Manual steps, handoffs, SLA bottlenecks vs. streamlined target flow | Forgetting exception / rejection loops |
| 2 | **System / Features** | Legacy tools / Excel vs. required App & Ops Portal capabilities | Mixing App and Ops Portal gaps |
| 3 | **Data** | Unstructured forms, duplicate records vs. clean schema, PII encryption | Missing historical data migration |
| 4 | **Integration** | Siloed systems vs. real-time APIs (OCR, Core Banking, SMS, Payment) | Omitting timeout/retry & fallback rules |
| 5 | **People & Operations** | Unclear roles vs. Maker–Checker permissions, SOPs, staff training | Ignoring Ops staff onboarding before Go-live |

> **Rule:** Draft across all 5 dimensions first, then deduplicate overlapping rows during final synthesis.

## 2. OOA Object Filtering Checklist
- [ ] **Is it an Attribute?** (*Full Name, DOB, National ID Number*) → Move into parent Object's Attributes.
- [ ] **Is it the System itself?** (*eKYC App, Ops Portal*) → That is the System Boundary, not an Object.
- [ ] **Is it a Synonym?** (*Client / Applicant / User* referring to the same person) → Merge into one canonical Object (`Customer`).
- [ ] **Are Implicit Objects captured?** (*"Customer submits eKYC"* → `OnboardingApplication`, `IdentityDocument`, `Account`).
- [ ] **Does it respect System Scope?** Only keep Objects whose lifecycle is actually stored/managed inside this project's scope.

## 3. Worked OOA Snapshot (Digital Onboarding eKYC)

| Object | Key Attributes | Key Methods | Relationships |
| :--- | :--- | :--- | :--- |
| `Customer` | `customer_id`, `full_name`, `phone`, `national_id`, `dob`, `email` | `register()`, `verifyOTP()`, `updateProfile()` | 1–N with `OnboardingApplication` |
| `OnboardingApplication` | `app_id`, `status`, `submitted_at`, `reject_reason`, `verified_by` | `submit()`, `verify()`, `approve()`, `reject()`, `expire()` | N–1 `Customer`, 1–1 `IdentityDocument` |
| `IdentityDocument` | `doc_id`, `id_type`, `front_img_ref`, `back_img_ref`, `ocr_score`, `liveness_score` | `capture()`, `extractOCR()`, `verifyLiveness()` | 1–1 `OnboardingApplication` |
| `PaymentAccount` | `account_no`, `cif`, `tier`, `status`, `opened_at` | `allocateNumber()`, `activate()`, `freeze()` | 1–1 `OnboardingApplication` |

---

## BABOK v3 Extensions: Functional Decomposition (BABOK 10.22) & Process Analysis (10.34)
- **Functional Decomposition (`10.22`):** Break complex business areas into hierarchical capabilities -> functions -> sub-processes before assigning `FR-xx` and `UC-xx`.
- **Process Analysis (`10.34`):** Apply SIPOC (Suppliers, Inputs, Process, Outputs, Customers) and bottleneck/handoff waste analysis before automating As-Is workflows. For upstream BACCM, SWOT, and Transition Requirements (`TRN-xx`), invoke `ba-strategy-analysis`.
