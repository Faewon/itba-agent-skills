---
name: ba-brd-writer
description: >-
  Author a structured Business Requirements Document (BRD) with traceable IDs (BR-xx, FR-xx, NFR-xx),
  MoSCoW prioritization, channel separation (Customer App vs. Ops Portal), quantified NFRs, and
  Security/Data Integrity gates. Use when the user provides business context or meeting minutes and
  asks to "write BRD", "create BRD", "business requirements", "function list", or "non-function list".
---

# BA BRD Writer (ITBA Standard)

## Purpose & Context
Transforms elicitation notes, stakeholder/scope artifacts, or raw problem statements into a traceable **Business Requirements Document (BRD)** linking business objectives (`OBJ-xx`) to Business Rules (`BR-xx`), Functional Requirements (`FR-xx`), and quantified Non-Functional Requirements (`NFR-xx`).

Refer to the document template in [assets/brd-template.md](./assets/brd-template.md), the NFR & MoSCoW guide in [references/brd-nfr-moscow.md](./references/brd-nfr-moscow.md), and industry compliance checks in [references/domain-guardrails.md](./references/domain-guardrails.md).

## Workflow

1. **Discovery Gate (Input Completeness Check):**
   - Verify whether **Business Objectives**, **Key Stakeholders**, and **In-Scope / Out-of-Scope** are present.
   - If any input is missing, still generate the BRD skeleton but flag missing facts as `[TO BE CONFIRMED]` — never invent KPIs or policies.

2. **Author Using [assets/brd-template.md](./assets/brd-template.md):**
   - Cover all 7 core sections: Executive Context & Objectives → Scope (In/Out, split **Customer App vs. Ops Portal**) → Key Stakeholders → **Business Rules (`BR-01..`)** → **Functional Requirements (`FR-01..`, MoSCoW)** → **Non-Functional Requirements (`NFR-01..`, quantified)** → Assumptions, Security Risks & Open Questions.

3. **Strictly Separate `BR`, `FR`, and `NFR`:**
   - **`BR-xx` (Business Rule):** Mandatory business/regulatory constraints (e.g., *"Applicants under 18 cannot open an eKYC account"*).
   - **`FR-xx` (Functional Requirement):** System capabilities explicitly tagged by channel (`App` vs. `Ops Portal`) and **MoSCoW** priority (`Must / Should / Could / Won't`).
   - **`NFR-xx` (Non-Functional Requirement):** Performance, concurrency, security, data integrity, and availability — **must include measurable metrics** per [references/brd-nfr-moscow.md](./references/brd-nfr-moscow.md).

4. **Security & Data Integrity Gate:**
   - Audit incoming stakeholder requests for **security or data-integrity violations** (e.g., allowing staff to receive KYC ID photos over external chat apps and upload them on behalf of customers in Ops Portal, storing unencrypted PII, or omitting `Idempotency Key` on financial APIs).
   - Never blindly accept unsafe requests into `FR-xx` — document them in **Security Risks & Pushback Recommendations** with a compliant alternative.

## Anti-Patterns & Guardrails
- **NEVER write vague NFRs** like *"fast, secure, user-friendly"* — quantify them (`< 1.0s` p95, `1,000 CCU`, `99.9%` uptime, `TLS 1.3` / `AES-256`, `Idempotency Key`).
- **NEVER tag every FR as `Must Have`:** If >70% are `Must`, flag MVP scope inflation for PO review.
- **NEVER mix Ops Portal back-office workflows into the Customer App list.**
- **NEVER omit traceable IDs (`BR-xx`, `FR-xx`, `NFR-xx`)** required by downstream modeling and review skills.

## Expected Deliverables
1. **Complete BRD** adhering to [assets/brd-template.md](./assets/brd-template.md).
2. **Security / NFR Audit Notes & Open Questions (`[TO BE CONFIRMED]`)**.
3. **Next Step Handoff:** Proceed to `ba-gap-ooa`, `ba-bpmn-architect`, or `ba-usecase-spec`.
