<div align="center">

<img src="assets/banner.png" alt="ITBA Agent Skills Banner" width="100%"/>

# ITBA Agent Skills

**Bilingual (EN / VI) Open-Standard Agent Skills Suite for IT Business Analysts & Business Analysts**

*Package repeatable BA workflows, anti-hallucination guardrails, templates, and deterministic validation checks into portable `SKILL.md` modules.*

<br/>

<p align="center">
  <a href="https://agentskills.io"><img src="https://img.shields.io/badge/Standard-agentskills.io-0284C7.svg?style=for-the-badge" alt="agentskills.io Standard"/></a>
  <a href="README.vi.md"><img src="https://img.shields.io/badge/Editions-EN%20%2B%20VI%20Parity-10B981.svg?style=for-the-badge" alt="EN and VI Parity"/></a>
  <a href="scripts/validate_skills.py"><img src="https://img.shields.io/badge/Validator-Python%203.10%2B-3776AB.svg?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.10+"/></a>
  <a href=".github/workflows/skills-checks.yml"><img src="https://img.shields.io/badge/CI-GitHub%20Actions-475569.svg?style=for-the-badge&logo=githubactions&logoColor=white" alt="GitHub Actions CI"/></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-059669.svg?style=for-the-badge" alt="MIT License"/></a>
</p>

**Language:** **English** | [Tiếng Việt](README.vi.md)

[Skill Overview](#skill-overview) •
[Core Capabilities](#core-capabilities-grid) •
[Architecture](#system-architecture) •
[Quick Start](#quick-start-guide) •
[Repository Structure](#repository-structure) •
[Testing & CI](#validation--ci) •
[Docs Index](docs/README.md)

</div>

---

> [!IMPORTANT]
> **WHY ITBA AGENT SKILLS?**
>
> General-purpose AI prompts break down on real IT Business Analysis work: every new chat forgets your Stakeholder Register schema, mixes tentative proposals into confirmed meeting decisions, writes vague NFRs (*"fast, secure"*), or invents business policies instead of flagging missing information.
>
> **ITBA Agent Skills** encodes repeatable ITBA operating procedures into portable `SKILL.md` modules with **Progressive Disclosure** (`SKILL.md` + `references/` + `assets/`) and **deterministic Python validation** so AI coding assistants produce consistent, auditable BA deliverables across Antigravity, Claude Code, Cursor, GitHub Copilot, Codex, and Gemini CLI.

> [!WARNING]
> **Scope & Current Status**
> - **Implemented & verified (Milestones 1–2):** 7 atomic skills shipped in both `skills/en/` and `skills/vi/` (`ba-stakeholder-scope`, `ba-meeting-minutes`, `ba-gap-ooa`, `ba-brd-writer`, `ba-bpmn-architect`, `ba-uml-state-activity`, `ba-usecase-spec` — 14 skill directories total), plus schema/parity validation (`scripts/validate_skills.py`), PlantUML State Graph auditor (`scripts/validate_state_puml.py`), Draw.io XML validator (`scripts/validate_drawio_xml.py`), installer (`scripts/install.sh`), unit tests (`tests/`), and CI workflow.
> - **Planned (Milestone 3):** Backlog authoring (`ba-user-story`) and cross-artifact traceability auditor (`ba-spec-reviewer` + `audit_spec_traceability.py`).
> - Skills guide AI agents using verified checklists, templates, and validators; human BA review and stakeholder sign-off remain mandatory before production handover.

---

## Skill Overview

Both `skills/en/` and `skills/vi/` maintain 100% structural and semantic parity, enforced automatically in CI:

| Skill | What it actually enforces | Bundled references & validators | EN | VI |
| :--- | :--- | :--- | :---: | :---: |
| **`ba-stakeholder-scope`** | Classifies stakeholders on the 4-quadrant Power–Interest Matrix, generates a 10-column `Stakeholder Register`, enforces `Strategy Owner = delivery team only`, sets IT frequency to *"As needed"*, and splits **Customer App vs. Ops Portal** scope. | `stakeholder-10-cols.md`, `worked-example-ekyc.md` | [EN](skills/en/ba-stakeholder-scope/SKILL.md) | [VI](skills/vi/ba-stakeholder-scope/SKILL.md) |
| **`ba-meeting-minutes`** | Separates raw elicitation notes into As-Is, To-Be, confirmed decisions (`DEC-xx`), owner-tracked Action Items, and unresolved `[TO BE CONFIRMED]` Open Questions (`OQ-xx`), plus a client confirmation email. | `elicitation-template.md`, `worked-example-mom.md` | [EN](skills/en/ba-meeting-minutes/SKILL.md) | [VI](skills/vi/ba-meeting-minutes/SKILL.md) |
| **`ba-gap-ooa`** | Runs 5-dimension GAP Analysis (Process, System, Data, Integration, Operations/Training) without conflating gaps with solutions, plus 5-step OOA separating external `Actors` from persistent `Objects`. | `gap-5-dimensions-ooa.md` | [EN](skills/en/ba-gap-ooa/SKILL.md) | [VI](skills/vi/ba-gap-ooa/SKILL.md) |
| **`ba-brd-writer`** | Produces traceable BRDs with `OBJ-xx`, `BR-xx`, `FR-xx` (MoSCoW + channel split), and quantified `NFR-xx` (`CCU`, `< 1s` p95, `Idempotency Key`, `TLS 1.3`/`AES-256`), with Security & Data Integrity pushback gates. | `brd-template.md`, `brd-nfr-moscow.md`, `domain-guardrails.md` | [EN](skills/en/ba-brd-writer/SKILL.md) | [VI](skills/vi/ba-brd-writer/SKILL.md) |
| **`ba-bpmn-architect`** | Models BPMN 2.0 (White-box vs. Black-box Pools, Sequence vs. Message Flows, Transactions, balanced Gateways) and exports editable `.drawio` (`mxGraphModel`) XML verified by self-healing validation. | `bpmn-drawio-rules.md`, `validate_drawio_xml.py` | [EN](skills/en/ba-bpmn-architect/SKILL.md) | [VI](skills/vi/ba-bpmn-architect/SKILL.md) |
| **`ba-uml-state-activity`** | Generates PlantUML State Diagrams and Swimlane Activity Diagrams (10 standard symbols), auditing state graphs deterministically for dead-ends and unreachable states. | `plantuml-state-activity.md`, `validate_state_puml.py` | [EN](skills/en/ba-uml-state-activity/SKILL.md) | [VI](skills/vi/ba-uml-state-activity/SKILL.md) |
| **`ba-usecase-spec`** | Produces PlantUML Use Case Diagrams (`<<include>>`, `<<extend>>`, Generalization) and full `UC-xx` specifications strictly separating `Trigger` vs. `Pre-Condition` and `Alternative` vs. `Exception` flows. | `usecase-rules-template.md` | [EN](skills/en/ba-usecase-spec/SKILL.md) | [VI](skills/vi/ba-usecase-spec/SKILL.md) |

---

## Core Capabilities Grid

| Anti-Hallucination Gate | Traceable ID Standard | Domain Security Guardrails | Deterministic Repo CI |
| :--- | :--- | :--- | :--- |
| • Mandatory `[TO BE CONFIRMED]` flags<br/>• Explicit `OQ-xx` open question tables<br/>• Separates proposals from `DEC-xx`<br/>• Never invents names, SLAs, or KPIs | • Standardized `OBJ`, `DEC`, `OQ` IDs<br/>• `BR-xx`, `FR-xx`, `NFR-xx` mapping<br/>• Channel split: App vs. Ops Portal<br/>• Ready for downstream `UC` / `US` RTM | • Banking/FinTech eKYC & PII checks<br/>• Maker–Checker (`Verify -> Approve`)<br/>• Pushback on unsafe chat-upload KYC<br/>• SaaS RBAC & Healthcare slot-locking | • YAML frontmatter & name validation<br/>• `<= 500` line Progressive Disclosure<br/>• Broken local link detection<br/>• Strict `skills/en/` ↔ `skills/vi/` parity |

---

## System Architecture

```mermaid
flowchart TD
    subgraph Input_Layer["1. RAW PROJECT INPUTS"]
        Brief["Project Brief / Business Context"]
        Notes["Raw Elicitation Notes / Transcripts"]
    end

    subgraph Skill_Pipeline["2. BILINGUAL AGENT SKILLS PIPELINE (skills/en & skills/vi)"]
        S1["ba-stakeholder-scope<br/>(Power-Interest · 10-Col Register · App vs. Ops Scope)"]
        S2["ba-meeting-minutes<br/>(DEC-xx · Action Items · OQ-xx · Confirm Email)"]
        S3["ba-brd-writer<br/>(BR / FR MoSCoW / Quantified NFR · Security Gate)"]
    end

    subgraph Reference_Layer["3. PROGRESSIVE DISCLOSURE KNOWLEDGE"]
        Refs["references/<br/>(Checklists · Domain Guardrails · Worked Examples)"]
        Assets["assets/<br/>(Standard BRD & Document Templates)"]
    end

    subgraph Quality_Layer["4. DETERMINISTIC VALIDATION & DISTRIBUTION"]
        Val["scripts/validate_skills.py<br/>(Schema · Links · EN <-> VI Parity)"]
        Tests["tests/test_validate_skills.py<br/>(Unittest Suite · GitHub Actions CI)"]
        Install["scripts/install.sh<br/>(--lang en|vi -> Global or Workspace)"]
    end

    Brief --> S1
    Notes --> S2
    S1 --> S3
    S2 --> S3
    Refs -.-> S1 & S2 & S3
    Assets -.-> S3
    S1 & S2 & S3 --> Val --> Tests
    S1 & S2 & S3 --> Install
```

---

## Quick Start Guide

### Requirements
- `bash` (for `scripts/install.sh`)
- Python 3.10+ (standard library only, for `scripts/validate_skills.py` and `tests/`)
- An `agentskills.io`-compatible agent tool (Antigravity, Gemini CLI, Claude Code, Cursor, GitHub Copilot, or OpenAI Codex)

### Installation

```bash
git clone https://github.com/Faewon/itba-agent-skills.git
cd itba-agent-skills

# Install English skills globally into ~/.gemini/config/skills/
./scripts/install.sh --lang en --global

# Or install Vietnamese skills into a project workspace (<project>/.agents/skills/)
./scripts/install.sh --lang vi --workspace /path/to/your-project
```

> [!NOTE]
> `scripts/install.sh` replaces any existing skill directory in the destination that shares the same name.

### Usage Example

Prompt your AI assistant naturally after installation:

```text
Analyze stakeholders using the Power-Interest Matrix, build a 10-column Stakeholder Register,
and separate In-Scope vs. Out-of-Scope (Customer App vs. Ops Portal) for our digital eKYC onboarding project.
```

---

## Repository Structure

```text
itba-agent-skills/
├── .github/workflows/skills-checks.yml   # GitHub Actions CI (skill validator + unittest)
├── assets/
│   └── banner.png                        # Reproducible hero banner
├── docs/
│   ├── README.md                         # Documentation navigation index
│   ├── en/METHODOLOGY.md                 # English ID conventions & quality gates
│   └── vi/METHODOLOGY.md                 # Vietnamese ID conventions & quality gates
├── scripts/
│   ├── build_banner.py                   # Pillow generator for assets/banner.png
│   ├── install.sh                        # One-command installer (--lang en|vi)
│   └── validate_skills.py                # Schema, link, and EN/VI parity validator
├── skills/
│   ├── en/                               # English Agent Skills edition
│   │   ├── ba-stakeholder-scope/
│   │   ├── ba-meeting-minutes/
│   │   └── ba-brd-writer/
│   └── vi/                               # Vietnamese Agent Skills edition
│       ├── ba-stakeholder-scope/
│       ├── ba-meeting-minutes/
│       └── ba-brd-writer/
├── tests/
│   └── test_validate_skills.py           # Automated repository integrity tests
├── README.md                             # English landing page
├── README.vi.md                          # Vietnamese landing page
└── LICENSE                               # MIT License
```

---

## Validation & CI

Run the full local verification suite from the repository root:

```bash
python3 scripts/validate_skills.py
python3 -m unittest discover -s tests -v
```

GitHub Actions executes both commands automatically on every `push` and `pull_request` via [`.github/workflows/skills-checks.yml`](.github/workflows/skills-checks.yml).

---

## License

MIT License — see [LICENSE](LICENSE).
