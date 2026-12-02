# Worked Example: Digital Banking eKYC DPIA (`PII-01`..`PII-03`)

- **`PII-01` (National ID & Biometric Selfie — Sensitive PII):** Collected under statutory KYC/AML obligation + explicit biometric consent; encrypted `AES-256-GCM` with HSM-managed keys; retained `10 years` post-account closure per banking law.
- **`PII-02` (Phone & Email — Basic PII):** Contractual basis for OTP/account alerts; marketing channel requires separate opt-in toggle; DSAR deletion/anonymization completed within `72 hours` (Decree 13) / `30 days` (GDPR).
- **`PII-03` (Cross-Border Safeguard):** Zero raw biometric images leave in-country region; anonymized telemetry only.
