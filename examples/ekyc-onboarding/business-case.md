# Business Case & Design Options — Digital Bank eKYC Onboarding

## 1. Design Options (BABOK 7.5)
- **`OPT-00` (Do Nothing / Baseline):** Retain branch-only onboarding; `$950,000` 3-year operational cost and continued 62% abandonment.
- **`OPT-01` (Create — Full In-House Build):** Build custom OCR/Liveness ML, Mobile App, and Ops Portal in-house.
- **`OPT-02` (Hybrid — Purchase COTS OCR + Build App & Ops Portal):** Integrate certified OCR/Liveness SaaS vendor while building Mobile App and 4-eyes Ops Portal in-house.

## 2. Financial Analysis Comparison (BABOK 10.20)

| Option ID | 3-Year TCO | 3-Year Benefits | ROI | NPV (@10%) | Payback Period |
| :-: | :---: | :---: | :---: | :---: | :---: |
| `OPT-00` | `$950,000` | `$0` | `0%` | `-$785,000` | `Never` |
| `OPT-01` | `$780,000` | `$1,150,000` | `47.4%` | `+$172,000` | `24 months` |
| `OPT-02` | `$420,000` | `$1,100,000` | `161.9%` | `+$510,000` | `11 months` |

## 3. Weighted Decision Matrix (BABOK 10.16 & 10.49)

| Criterion | Weight (%) | OPT-00 | OPT-01 | OPT-02 |
| :--- | :-: | :-: | :-: | :-: |
| Regulatory & Functional Fit | 35% | 1 | 4 | 5 |
| 3-Year TCO & NPV Return | 30% | 1 | 3 | 5 |
| Time-to-Market | 20% | 5 | 2 | 4 |
| Vendor SLA & Security Stability | 15% | 2 | 4 | 4 |

## 4. Solution Recommendation (BABOK 7.6)
- **Recommended Option:** **`OPT-02` (Hybrid)** — maximizes NPV (`+$510,000`), achieves fastest Payback (`11 months`), and minimizes regulatory risk.
