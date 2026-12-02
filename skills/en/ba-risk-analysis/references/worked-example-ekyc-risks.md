# Worked Example: Digital Bank eKYC — Risk Register

- **`RSK-01` (Exposure 16 — High):** External OCR vendor outage during peak campaigns -> **Mitigate** via secondary fallback OCR provider + `PENDING_RECONCILIATION` queue (Owner: Tech Lead).
- **`RSK-02` (Exposure 20 — Critical):** Staff collecting customer ID photos via chat apps -> **Avoid** by blocking manual proxy upload in Ops Portal and enforcing encrypted in-app resubmission (Owner: Compliance Lead).
