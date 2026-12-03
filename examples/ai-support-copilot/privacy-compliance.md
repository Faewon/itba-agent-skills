# Privacy, DPIA & Regulatory Compliance Specification — Enterprise AI Support Copilot

- **Linked Requirements:** `FR-01`, `FR-03`, `BR-01`, `NFR-04`
- **Applicable Frameworks:** **GDPR (EU)**, **Vietnam Decree 13/2023/ND-CP**, **Singapore PDPA**, and **ISO 27001**.

## 1. Personal Data Inventory (`PII-xx`)
| PII ID | Data Element | Classification | Lawful Basis | Encryption | Retention TTL |
| :-: | :--- | :--- | :--- | :--- | :--- |
| `PII-01` | Customer Email & Phone | Standard PII | Contractual Necessity + Explicit Consent | `TLS 1.3` + `AES-256` | `24 months` post-closure |
| `PII-02` | National ID / Payment Token (if pasted in chat) | Sensitive PII | Redacted immediately pre-egress (`BR-01`) | Never persisted in plaintext; masked at ingest | `0 days` (ephemeral redaction) |
| `PII-03` | Support Chat Transcript | Contextual Personal Data | Legitimate Interest / Support Quality | `TLS 1.3` + `AES-256` | `12 months`, then anonymized |

## 2. Lawful Basis & Granular Consent Matrix
- **Core Support Assistance:** Processed under contractual necessity; user informed via inline privacy notice before first message.
- **AI Quality Evaluation Opt-In:** Separate, unbundled opt-in checkbox (never pre-ticked) stored in an immutable Consent Ledger with `user_id`, `consent_version`, `timestamp_utc`, and `channel`.

## 3. Data Retention, Anonymization & DSAR Right-to-Erasure SLA
- **DSAR Execution SLA:** Access and erasure requests fulfilled within `<= 72 hours` (Vietnam Decree 13) and `<= 30 calendar days` (GDPR).
- **Automated Purge Pipeline:** Daily scheduled job (`02:00 UTC`) hard-deletes expired `PII-01` records and irreversibly anonymizes `PII-03` transcripts while preserving non-PII aggregate metrics and immutable erasure proof logs.

## 4. DPIA (Data Protection Impact Assessment) Risks & Mitigations
| DPIA ID | Privacy Risk | Likelihood × Impact | Mitigation Control |
| :-: | :--- | :---: | :--- |
| `DPIA-01` | Unintended Sensitive PII egress to third-party LLM API | Medium × High | Mandatory deterministic pre-egress redaction proxy (`BR-01`) + zero-retention enterprise LLM contract |
| `DPIA-02` | Cross-tenant retrieval leakage in RAG vector store | Low × Critical | Strict server-side `tenant_id` metadata filter enforced on every vector query + automated integration test |

## 5. Cross-Border Transfer & Encryption Controls
- **Data Residency:** Primary PostgreSQL & vector store hosted in regional EU/APAC clusters matching tenant jurisdiction.
- **Cross-Border Safeguards:** Standard Contractual Clauses (SCCs) + Decree 13 cross-border impact dossier filed prior to Go-Live; zero model-provider training on customer prompts (`opt-out` contractually bound).
- **Cryptographic Controls:** `TLS 1.3` for all transport hops; `AES-256-GCM` with tenant KMS key rotation every `90 days`.
