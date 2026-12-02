# 90-Day Post-Launch Solution Evaluation — Digital Bank eKYC Onboarding

## 1. Balanced Scorecard Performance Analysis (BABOK 8.1, 8.2 & 10.3)

| KPI ID | Dimension | Metric | Target | Actual | Variance |
| :-: | :--- | :--- | :---: | :---: | :---: |
| `KPI-01` | Financial | Acquisition cost per activated account | `$4.00` | `$4.35` | `+$0.35` |
| `KPI-02` | Customer | Mobile straight-through completion rate | `>= 80%` | `74%` | `-6.0%` |
| `KPI-03` | Business Process | Ops 4-eyes review SLA (p95) | `< 15 min` | `11 min` | `-4 min (Pass)` |
| `KPI-04` | Learning & Growth | Ops officers certified on 4-eyes SOP | `100%` | `98%` | `-2.0%` |

## 2. Solution Limitations (`SLIM-xx` — BABOK 8.3)
- **`SLIM-01`:** Mobile camera capture lacks low-light glare detection, causing 11% avoidable OCR retries on older Android handsets.

## 3. Enterprise Limitations (`ELIM-xx` — BABOK 8.4)
- **`ELIM-01`:** Branch staff bonuses still incentivize in-branch paper openings over digital self-service referrals.

## 4. Recommended Actions to Increase Value (BABOK 8.5)
- **Sunk Cost Rule:** Legacy branch scanner investment is treated strictly as **Sunk Cost** and excluded from forward decisions.
- **`REC-01` (Identify Additional Capabilities):** Implement glare-detection guidance in `SCR-01` via formal Change Request.
- **`REC-02` (Organizational Change):** Align branch referral incentives with mobile eKYC activations and **Retire Solution** legacy paper forms.
