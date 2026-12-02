# Privacy, DPIA & Regulatory Compliance Specification

## 1. Applicable Regulatory Frameworks
- **Frameworks:** GDPR (EU), Vietnam Decree 13/2023/ND-CP, PDPA, PCI-DSS v4.0, ISO/IEC 27001.

## 2. Personal Data Inventory (`PII-xx`) & Lawful Basis / Consent Matrix
| PII ID | Data Element | Classification | Lawful Basis | Consent Required | Storage Encryption |
| :-: | :--- | :---: | :--- | :-: | :--- |
| `PII-01` | National ID & Biometric Liveness | Sensitive PII | Legal Obligation + Explicit Consent | Yes (Unbundled) | `AES-256` + HSM |
| `PII-02` | Full Name, Mobile Phone, Email | Basic PII | Contract Performance | Marketing Opt-In Only | `AES-256` at rest / `TLS 1.3` |

## 3. Data Retention & DSAR Right-to-Erasure SLA
- **Retention Schedule:** KYC/AML records retained `10 years` after account closure; marketing logs purged after `24 months` of inactivity.
- **DSAR / Erasure Runbook:** Fulfill access/deletion requests within `72 hours` (Decree 13) / `30 days` (GDPR) using crypto-shredding + anonymization while preserving immutable financial ledgers.

## 4. DPIA Risk Assessment & Mitigations
| DPIA Risk | Severity | Control & Technical Mitigation |
| :--- | :-: | :--- |
| Unauthorized Ops staff viewing biometric images | High | RBAC least privilege, masked UI preview, WORM audit log on every view |
| Data breach in transit or backup | High | `TLS 1.3`, `AES-256` encrypted backups, `72-hour` breach notification runbook |

## 5. Cross-Border Transfer & Sub-Processor Controls
- Primary PII database hosted in-country; any cross-border analytics transfer requires prior anonymization, Standard Contractual Clauses (SCC), and filed Transfer Impact Assessment.
