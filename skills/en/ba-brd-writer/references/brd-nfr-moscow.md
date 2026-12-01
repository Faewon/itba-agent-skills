# Reference: Quantifying NFRs, MoSCoW & App vs. Ops Portal Split

## 1. Quantifying Non-Functional Requirements (NFRs)

| NFR Category | Vague (Reject) | Quantified & Testable (Accept) |
| :--- | :--- | :--- |
| **Performance** | System responds quickly | API response time p95 `< 1.0s` for lookup actions, `< 3.0s` for OCR/eKYC verification |
| **Scalability / CCU** | Handles peak traffic well | Sustains at least `1,000 CCU` (Concurrent Users) with `< 10%` latency degradation |
| **Availability (SLA)** | Always available | Monthly uptime `>= 99.9%` (planned maintenance window restricted to 00:00–04:00) |
| **Data Integrity** | No duplicate transactions | All transaction/application creation APIs enforce `Idempotency Key` to prevent double-submit |
| **Security & PII** | High security | TLS 1.3 in transit; AES-256 at rest for PII/National ID; JWT expiry `15 minutes`; immutable Audit Log (who, what, when, IP) |

## 2. MoSCoW Prioritization Rules
- **M — Must Have:** Mandatory for Go-live, regulatory compliance, or core value delivery.
- **S — Should Have:** High value, but temporary manual workaround exists if deadline tightens.
- **C — Could Have:** Nice-to-have UX enhancements if capacity permits.
- **W — Won't Have (this time):** Explicitly excluded from the current release to prevent scope creep.

## 3. Customer App vs. Ops Portal Separation
- **Customer App / Web:** Strictly self-service journeys (registration, data entry, document capture, status tracking, notifications).
- **Ops Portal (Back-Office):**
  - Search cases by practical attributes (*Full Name, Phone, National ID, Status, Date Range*) — avoid requiring internal IDs not yet generated (such as `CIF` on new onboarding cases).
  - Enforce **Maker–Checker (Verify → Approve)** four-eyes approval for sensitive actions.
  - Require **immutable Audit Logs** and **standardized rejection reason codes** (avoid free-text-only rejections that break reporting).
- **Security Pushback Rule:** Politely reject requests allowing staff to receive sensitive customer documents via external chat apps (Zalo/WhatsApp/Messenger) to upload on the customer's behalf in Ops Portal — this violates **Security** and **Data Integrity**.
