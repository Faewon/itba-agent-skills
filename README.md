<div align="center">

<img src="assets/banner.png" alt="ITBA Agent Skills Banner" width="100%"/>

# ITBA Agent Skills

**Bilingual (EN / VI) Open-Standard Agent Skills Suite & Offline Knowledge Engine for IT Business Analysts**

*Turn raw stakeholder briefs into traceable BRDs, BPMN 2.0 Draw.io XML, validated PlantUML state machines, INVEST User Stories, and audited specifications across 6 AI coding platforms.*

<br/>

<p align="center">
  <a href="https://agentskills.io"><img src="https://img.shields.io/badge/Standard-agentskills.io-0284C7.svg?style=for-the-badge" alt="agentskills.io Standard"/></a>
  <a href="#skill-catalog-9-skills-x-en--vi"><img src="https://img.shields.io/badge/Skills-9%20x%20EN%2FVI%20(18%20Dirs)-059669.svg?style=for-the-badge" alt="9 Bilingual Skills"/></a>
  <a href="#offline-knowledge-engine--blueprint-preview"><img src="https://img.shields.io/badge/Knowledge_Base-62%20Structured%20Rules-111827.svg?style=for-the-badge" alt="62 Structured Rules"/></a>
  <a href=".github/workflows/skills-checks.yml"><img src="https://img.shields.io/badge/CI-GitHub%20Actions-475569.svg?style=for-the-badge&logo=githubactions&logoColor=white" alt="GitHub Actions CI"/></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-059669.svg?style=for-the-badge" alt="MIT License"/></a>
</p>

**Language:** **English** | [Tiếng Việt](README.vi.md)

[Blueprint Preview](#offline-knowledge-engine--blueprint-preview) •
[Skill Catalog](#skill-catalog-9-skills-x-en--vi) •
[Industry Coverage](#industry-coverage) •
[Architecture](#system-architecture) •
[Installation](#multi-platform-installation) •
[Testing & CI](#validation--ci) •
[Docs Index](docs/README.md)

</div>

---

> [!IMPORTANT]
> **WHY ITBA AGENT SKILLS?**
>
> Ad-hoc AI prompts fail on real IT Business Analysis: every new chat forgets your 10-column `Stakeholder Register`, blurs undecided proposals into confirmed decisions, writes unmeasurable NFRs (*"fast, secure"*), or hallucinates policies instead of flagging missing facts.
>
> **ITBA Agent Skills** combines **9 atomic `SKILL.md` modules** (in both English and Vietnamese), a **5-table CSV Knowledge Base (62 verified rules)** with an **offline BM25 search & blueprint engine**, and **5 deterministic Python validators** so AI agents produce consistent, review-ready BA deliverables.

---

## Offline Knowledge Engine & Blueprint Preview

Generate a domain-grounded **ITBA Master Blueprint** offline in one command (zero API keys, pure Python standard library):

```bash
python3 scripts/ba_blueprint.py "online eKYC banking onboarding" --project "Digital Bank eKYC" --persist ./ba-spec
```

```text
+--------------------------------------------------------------------------------------+
| ITBA MASTER BLUEPRINT: DIGITAL BANK EKYC                                             |
| DOMAIN: Digital Banking eKYC Onboarding (Finance)  |  ID: DOM-01                     |
+--------------------------------------------------------------------------------------+
|                                                                                      |
|   CHANNEL SPLIT:                                                                     |
|      Customer Mobile App (self-service eKYC) vs. Ops Portal (Verify ->               |
|      Approve/Reject, standardized reason codes, Audit Log)                           |
|                                                                                      |
|   KEY STAKEHOLDERS:                                                                  |
|      Sponsor (Head of Digital); Product Owner; Ops Verification Staff; Compliance &  |
|      Risk; Core Banking & eKYC IT; Retail Customers                                  |
|                                                                                      |
|   CORE OOA OBJECTS:                                                                  |
|      Customer; OnboardingApplication; IdentityDocument; PaymentAccount; AuditLog     |
|                                                                                      |
|   MANDATORY CONTROLS:                                                                |
|      Liveness anti-spoofing; TLS 1.3 + AES-256 PII encryption; Maker-Checker 4-eyes  |
|      approval; immutable Audit Log; Idempotency Key on submission                    |
|                                                                                      |
|   QUANTIFIED NFR TARGETS:                                                            |
|      - [NFR-06 Security PII] TLS 1.3 in transit; AES-256 at rest for PII (National   |
|        ID, phone, DOB); zero plaintext PII in application logs                       |
|      - [NFR-08 Auditability] Immutable Audit Log recording actor_id, role, action,   |
|        entity_id, before/after state, timestamp (UTC), and IP/Device ID              |
|      - [NFR-04 Data Integrity] All create/payment/submission APIs enforce an         |
|        Idempotency Key (24h TTL) preventing duplicate execution on retry             |
|      - [NFR-01 Performance] API p95 response time < 1.0s for standard reads/lookups; |
|        < 3.0s for external OCR/eKYC verification                                     |
|                                                                                      |
|   ANTI-PATTERNS TO AVOID:                                                            |
|      x [DOMAIN] Never allow staff to receive KYC photos via Zalo/chat to upload on   |
|        Ops Portal; never require CIF before account creation                         |
|      x [AP-10] Accepting requests for staff to collect KYC photos via chat apps and  |
|        upload on Ops Portal                                                          |
|                                                                                      |
|   PRE-DELIVERY QUALITY GATES:                                                        |
|      [ ] (Critical) Zero dead-end states, zero unreachable states, and explicit      |
|          timeout/cancel/reject transitions                                           |
|      [ ] (Critical) Every Must-Have FR-xx has a unique ID and maps to at least one   |
|          UC-xx or US-xx                                                              |
|                                                                                      |
+--------------------------------------------------------------------------------------+
```

Query any knowledge table directly with Vietnamese diacritic-insensitive BM25 search:

```bash
python3 scripts/search.py "đặt lịch phòng khám" --domain domains --top 2
python3 scripts/search.py "idempotency pii" --domain nfr --top 4
python3 scripts/search.py "actor object" --domain glossary --top 3
```

---

## Skill Catalog (9 Skills x EN / VI)

Both `skills/en/` and `skills/vi/` ship **9 atomic skills (18 directories total)** maintained in strict CI-enforced parity:

| Stage | Skill | What it enforces | References & Validators | EN | VI |
| :---: | :--- | :--- | :--- | :---: | :---: |
| **1. Discovery** | **`ba-stakeholder-scope`** | 4-quadrant Power–Interest Matrix, 10-column `Stakeholder Register`, `Strategy Owner = delivery team only`, IT frequency *"As needed"*, App vs. Ops Portal split | `stakeholder-10-cols.md`, `worked-example-ekyc.md` | [EN](skills/en/ba-stakeholder-scope/SKILL.md) | [VI](skills/vi/ba-stakeholder-scope/SKILL.md) |
| **1. Discovery** | **`ba-meeting-minutes`** | Separates raw notes into As-Is, To-Be, confirmed decisions (`DEC-xx`), owner-tracked Action Items, `[TO BE CONFIRMED]` Open Questions (`OQ-xx`), and confirmation email | `elicitation-template.md`, `worked-example-mom.md` | [EN](skills/en/ba-meeting-minutes/SKILL.md) | [VI](skills/vi/ba-meeting-minutes/SKILL.md) |
| **2. Analysis** | **`ba-gap-ooa`** | 5-dimension GAP Analysis (never mixes Solution into Gap) + 5-step OOA separating external `Actors` from persistent `Objects` | `gap-5-dimensions-ooa.md` | [EN](skills/en/ba-gap-ooa/SKILL.md) | [VI](skills/vi/ba-gap-ooa/SKILL.md) |
| **2. Analysis** | **`ba-brd-writer`** | Traceable BRDs (`OBJ/BR/FR/NFR`), MoSCoW prioritization, quantified NFRs, and Security/Data Integrity pushback gates | `brd-template.md`, `brd-nfr-moscow.md`, `domain-guardrails.md` | [EN](skills/en/ba-brd-writer/SKILL.md) | [VI](skills/vi/ba-brd-writer/SKILL.md) |
| **3. Modeling** | **`ba-bpmn-architect`** | BPMN 2.0 (White-box vs. Black-box Pools, Sequence vs. Message Flows, Transactions, balanced Gateways) → editable `.drawio` XML | `bpmn-drawio-rules.md`, `validate_drawio_xml.py` | [EN](skills/en/ba-bpmn-architect/SKILL.md) | [VI](skills/vi/ba-bpmn-architect/SKILL.md) |
| **3. Modeling** | **`ba-uml-state-activity`** | PlantUML State & Swimlane Activity Diagrams (10 standard symbols) + deterministic graph audit for dead-end/unreachable states | `plantuml-state-activity.md`, `validate_state_puml.py` | [EN](skills/en/ba-uml-state-activity/SKILL.md) | [VI](skills/vi/ba-uml-state-activity/SKILL.md) |
| **3. Modeling** | **`ba-usecase-spec`** | PlantUML Use Case Diagrams (`<<include>>`, `<<extend>>`, Generalization) + `UC-xx` specs separating `Trigger` vs. `Pre-Condition` and `Alternative` vs. `Exception` | `usecase-rules-template.md` | [EN](skills/en/ba-usecase-spec/SKILL.md) | [VI](skills/vi/ba-usecase-spec/SKILL.md) |
| **4. Backlog** | **`ba-user-story`** | Sprint-ready User Stories (`US-xx`) with 2–4 testable `Given/When/Then` ACs and automatic **INVEST** story splitting | `invest-gwt-guide.md` | [EN](skills/en/ba-user-story/SKILL.md) | [VI](skills/vi/ba-user-story/SKILL.md) |
| **4. Quality Gate** | **`ba-spec-reviewer`** | 12-rule severity audit (`Critical / Major / Minor`), cross-artifact `FR <-> UC/US` traceability check, and `PASS / FAIL` sign-off verdict | `review-rubric.md`, `audit_spec_traceability.py` | [EN](skills/en/ba-spec-reviewer/SKILL.md) | [VI](skills/vi/ba-spec-reviewer/SKILL.md) |

---

## Industry Coverage

Built-in domain playbooks in [`data/domains.csv`](data/domains.csv) ground stakeholders, OOA objects, channel splits, and compliance controls across 8 sectors:

| Sector | Covered Domains | Key Built-in Controls |
| :--- | :--- | :--- |
| **Finance & Banking** | Digital Banking eKYC, E-Wallet & Payments, Digital Lending & BNPL | Liveness, Maker–Checker 4-eyes, atomic double-entry ledger, Idempotency Key, TOCTOU lock, IFRS9/Basel logging |
| **Enterprise SaaS** | B2B HRM / CRM / ERP | Multi-tenant isolation, RBAC matrix, Soft Delete audit trails, row-level CSV import validation |
| **Healthcare** | Clinic Booking & EHR | Receptionist vs. Doctor privacy split, 5–10 min concurrent slot locking |
| **Commerce & Ops** | E-Commerce Fulfillment, Logistics & Fleet, EdTech LMS | Inventory TTL reservation, atomic voucher claim, offline-first POD sync, exam auto-submit |

---

## System Architecture

```mermaid
flowchart TD
    subgraph KB["1. STRUCTURED KNOWLEDGE BASE (data/*.csv — 62 Rules)"]
        D1["domains.csv (8) · nfr-benchmarks.csv (12)"]
        D2["ba-anti-patterns.csv (14) · glossary-itba.csv (16) · review-checklist.csv (12)"]
    end

    subgraph Engine["2. OFFLINE REASONING ENGINE (scripts/)"]
        Search["search.py (BM25 EN/VI Diacritic-Insensitive)"]
        Blue["ba_blueprint.py (ASCII + MASTER.md Generator)"]
    end

    subgraph Pipeline["3. 9-SKILL BILINGUAL PIPELINE (skills/en & skills/vi)"]
        P1["Discovery: ba-stakeholder-scope · ba-meeting-minutes"]
        P2["Analysis: ba-gap-ooa · ba-brd-writer"]
        P3["Modeling: ba-bpmn-architect · ba-uml-state-activity · ba-usecase-spec"]
        P4["Backlog & QA: ba-user-story · ba-spec-reviewer"]
    end

    subgraph Auditors["4. DETERMINISTIC VALIDATORS & CI"]
        V1["validate_skills.py (Schema & EN<->VI Parity)"]
        V2["validate_data.py (CSV Integrity)"]
        V3["validate_state_puml.py · validate_drawio_xml.py · audit_spec_traceability.py"]
    end

    D1 & D2 --> Search --> Blue
    Search -.-> P1 & P2 & P3 & P4
    P1 --> P2 --> P3 --> P4
    P3 & P4 --> V3
    P1 & P2 & P3 & P4 --> V1
    D1 & D2 --> V2
```

---

## Multi-Platform Installation

### Requirements
- `bash` (for `scripts/install.sh`)
- Python 3.10+ (standard library only — zero external packages required for search, blueprint, or validators)

### Install in One Command

```bash
git clone https://github.com/Faewon/itba-agent-skills.git
cd itba-agent-skills

# Install English skills globally for Antigravity (~/.gemini/config/skills/)
./scripts/install.sh --lang en --target antigravity --global

# Install Vietnamese skills into a project for Claude Code, Cursor, Copilot, Codex, Windsurf, or all
./scripts/install.sh --lang vi --target claude --workspace /path/to/your-project
./scripts/install.sh --lang en --target all --workspace /path/to/your-project
```

| `--target` | Global Path (`--global`) | Workspace Path (`--workspace <dir>`) |
| :--- | :--- | :--- |
| `antigravity` *(default)* | `~/.gemini/config/skills/` | `<dir>/.agents/skills/` |
| `claude` | `~/.claude/skills/` | `<dir>/.claude/skills/` |
| `cursor` | `~/.cursor/skills/` | `<dir>/.cursor/skills/` |
| `copilot` | `~/.copilot/skills/` | `<dir>/.github/skills/` |
| `codex` | `~/.codex/skills/` | `<dir>/.codex/skills/` |
| `windsurf` | `~/.codeium/windsurf/skills/` | `<dir>/.windsurf/skills/` |
| `all` | Installs into all 6 global locations | Installs into all 6 workspace locations |

> [!NOTE]
> `scripts/install.sh` replaces any existing skill directory in the destination that shares the same name.

---

## Verified End-to-End Showcase

Explore [`examples/ekyc-onboarding/`](examples/ekyc-onboarding/) for a complete verified artifact set (`brd.md`, `use-cases.md`, `lifecycle.puml`, `process.drawio`) audited by all three deterministic validators in CI.

---

## Validation & CI

Run the full verification suite from the repository root:

```bash
python3 scripts/validate_skills.py
python3 scripts/validate_data.py
python3 scripts/validate_state_puml.py examples/ekyc-onboarding/lifecycle.puml
python3 scripts/validate_drawio_xml.py examples/ekyc-onboarding/process.drawio
python3 scripts/audit_spec_traceability.py examples/ekyc-onboarding/
python3 -m unittest discover -s tests -v
```

GitHub Actions executes skill validation, CSV validation, and all unit tests automatically on every `push` and `pull_request` via [`.github/workflows/skills-checks.yml`](.github/workflows/skills-checks.yml).

---

## License

MIT License — see [LICENSE](LICENSE).
