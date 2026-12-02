# Business Case, Design Options & Financial Value Analysis

- **Project Name:** `<Project Name>`
- **Discount Rate (Hurdle Rate):** `10%` ｜ **Evaluation Horizon:** `3 Years`

---

## 1. Design Options & Solution Approaches (BABOK 7.5)

| Option ID | Solution Approach | Description & Requirements Allocation |
| :-: | :---: | :--- |
| `OPT-00` | Do Nothing | Maintain legacy manual branch intake; zero upfront capex but ongoing 62% abandonment and high unit cost. |
| `OPT-01` | Create (Full Build) | Build custom OCR/Liveness engine, Mobile App, and Ops Portal completely in-house. |
| `OPT-02` | Hybrid (Purchase + Create) | Purchase certified external OCR/Liveness API (COTS) + build custom Mobile App and 4-Eyes Ops Portal in-house. |

---

## 2. Financial Analysis Comparison (BABOK 10.20)

| Option ID | 3-Year TCO (USD) | 3-Year Gross Benefits (USD) | ROI (%) | NPV (@10%) | IRR (%) | Payback Period |
| :-: | :---: | :---: | :---: | :---: | :---: | :---: |
| `OPT-00` | `$950,000` | `$0` | `0%` | `-$785,000` | `N/A` | `Never` |
| `OPT-01` | `$780,000` | `$1,150,000` | `47.4%` | `+$172,000` | `21%` | `24 months` |
| `OPT-02` | `$420,000` | `$1,100,000` | `161.9%` | `+$510,000` | `68%` | `11 months` |

---

## 3. Weighted Decision Matrix & Vendor Assessment (BABOK 10.16 & 10.49)

| Evaluation Criterion | Weight (%) | OPT-00 (1-5) | OPT-01 (1-5) | OPT-02 (1-5) |
| :--- | :-: | :-: | :-: | :-: |
| Functional & Compliance Fit | 30% | 1 | 4 | 5 |
| 3-Year TCO & Financial Return (NPV/ROI) | 25% | 1 | 3 | 5 |
| Time-to-Market & Delivery Risk | 20% | 5 | 2 | 4 |
| Security, SLA & Vendor Stability | 15% | 2 | 4 | 4 |
| Operational Maintainability | 10% | 2 | 3 | 4 |

---

## 4. Solution Recommendation (BABOK 7.6)
- **Recommended Option:** **`OPT-02` (Hybrid — Certified OCR/Liveness COTS + Custom App & 4-Eyes Ops Portal)**.
- **Rationale:** Delivers highest NPV (`+$510,000`), fastest Payback (`11 months`), and lowest regulatory/delivery risk while preserving full ownership of customer UX and Maker-Checker governance.
