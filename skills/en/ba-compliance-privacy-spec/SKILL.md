---
name: ba-compliance-privacy-spec
description: >-
  Author enterprise Privacy, Data Protection Impact Assessment (DPIA), and
  Regulatory Compliance specifications covering PII inventories (PII-xx), Lawful
  Basis and Consent matrices (GDPR, PDPA, Vietnam Decree 13/2023/ND-CP, APPI,
  PIPL), Data Retention and DSAR Right-to-Erasure SLAs, Cross-Border Transfer
  controls, and PCI-DSS/ISO 27001 mapping. Use when specifying personal data
  governance or regulatory privacy compliance. Do NOT use for RBAC role tables
  (use ba-rbac-audit-spec) or database ERDs (use ba-erd-data-model).
license: MIT
compatibility: Designed for AI coding agents supporting the agentskills.io 5-component specification
metadata:
  author: itba-agent-skills
  version: \"1.1.0\"
  language: en
  category: business-analysis
---

# Privacy, DPIA & Regulatory Compliance Specification (`PII-xx`)

## When NOT to Use This Skill
- For role-permission matrices and Maker-Checker SoD -> use `ba-rbac-audit-spec`.
- For physical/logical table schemas -> use `ba-erd-data-model`.
- For general project risk registers -> use `ba-risk-analysis`.

## Input Discovery Gate
Confirm: (1) target jurisdictions (GDPR, PDPA, Vietnam Decree 13/2023/ND-CP, Japan APPI, China PIPL, PCI-DSS), (2) basic vs. sensitive personal data elements, (3) cross-border hosting/sub-processors, and (4) statutory retention windows. Mark missing legal parameters `[TO BE CONFIRMED]`.

## Execution Workflow
1. **Build PII Inventory (`PII-xx`):** Classify every personal/sensitive field using [references/privacy-dpia-frameworks-guide.md](./references/privacy-dpia-frameworks-guide.md) and [assets/privacy-frameworks-config.json](./assets/privacy-frameworks-config.json).
2. **Map Lawful Basis & Granular Consent:** Populate [templates/privacy-compliance-template.md](./templates/privacy-compliance-template.md) separating mandatory contractual processing from opt-in marketing/analytics consent (with withdrawal flow).
3. **Define Retention, DSAR Erasure SLAs & DPIA Controls:** Specify statutory retention, crypto-shredding/anonymization for Right-to-Erasure (`72h`–`30d` SLA), cross-border transfer safeguards, and DPIA risk mitigations (see [references/worked-example-fintech-dpia.md](./references/worked-example-fintech-dpia.md)).
4. **Deterministic Validation Gate:**
   ```bash
   python3 ./scripts/validate_privacy_compliance.py <path/to/privacy-compliance.md>
   ```

## Anti-Patterns & Guardrails
- **NEVER bundle marketing consent into mandatory Terms of Service** — consent must be unbundled, affirmative, timestamped, and revocable.
- **NEVER specify hard `DELETE` on regulated financial/audit tables** — use anonymization/crypto-shredding while preserving statutory ledger retention.
- **NEVER omit DSAR turnaround SLAs** (e.g., `72 hours` under Vietnam Decree 13 / `30 days` under GDPR).
- **NEVER invent legal retention periods:** flag unverified statutory timelines `[TO BE CONFIRMED]`.

## Deliverables
1. Verified Privacy & DPIA Compliance Specification (`PII-xx`) passing [scripts/validate_privacy_compliance.py](./scripts/validate_privacy_compliance.py).
