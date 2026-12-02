# Reference: Privacy Frameworks (GDPR, Decree 13, PDPA, APPI, PIPL) & DPIA Guide

## 1. Key Regional Requirements
- **GDPR (EU):** Explicit Lawful Basis (Art. 6/9), unbundled opt-in consent, `30-day` DSAR response, `72-hour` breach notification, SCCs for cross-border transfers.
- **Vietnam Decree 13/2023/ND-CP:** Strict split of Basic vs. Sensitive Personal Data, mandatory DPIA & Cross-Border Transfer Impact Assessment dossier filed within `60 days`, `72-hour` DSAR fulfillment & breach notice to A05.
- **Japan APPI / China PIPL / SEA PDPA:** Purpose specification, separate consent for sensitive data & overseas provision, mandatory security safeguards (`TLS 1.3`, `AES-256`, access audit logs).

## 2. Retention vs. Right-to-Erasure Conflict Pattern
- Never delete accounting/AML ledger rows during statutory retention (e.g., `5–10 years`). Instead, decouple identity via tokenization/crypto-shredding so PII is erased while financial totals remain auditable.
