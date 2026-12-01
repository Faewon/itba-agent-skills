# ITBA Agent Skills (`itba-agent-skills`)

**Language:** **English** | [Tiếng Việt](README.vi.md)

**An open-standard [`agentskills.io`](https://agentskills.io) Agent Skills suite for IT Business Analysts (ITBA) & Business Analysts (BA)** — packaging the end-to-end business analysis lifecycle (discovery, elicitation, requirements engineering, UML/BPMN modeling, and cross-artifact auditing) into modular, reusable skills compatible with **Antigravity**, **Claude Code**, **Cursor**, **GitHub Copilot**, **OpenAI Codex**, and **Gemini CLI**.

---

## Core Design Principles

1. **Atomic Chained Workflow:** One skill per BA discipline, connected by standardized inputs, outputs, and stage **Quality Gates**.
2. **Anti-Hallucination & Socratic Guardrails:** Missing facts are always flagged `[TO BE CONFIRMED]` and collected into Open Questions (`OQ-xx`) instead of letting the AI invent business rules.
3. **Production-Ready References (`references/` & `assets/`):** Each skill bundles actionable checklists, templates, domain guardrails (Banking/FinTech, SaaS, Healthcare), and worked examples for consistent, review-ready output.
4. **Deterministic Python Validation (`scripts/`):** Automated validation for skill schemas, EN/VI parity, PlantUML state graphs, and requirements traceability (`BR ↔ FR ↔ UC`).
5. **Dual-Language Distribution (`skills/en/` & `skills/vi/`):** Full native-quality English and Vietnamese editions maintained in lockstep.

---

## Skill Catalog (English & Vietnamese)

```mermaid
flowchart LR
    S1["1. ba-stakeholder-scope"] --> S2["2. ba-meeting-minutes"]
    S2 --> S3["3. ba-gap-ooa"]
    S3 --> S4["4. ba-brd-writer"]
    S4 --> S5["5. ba-user-story"]
    S4 --> S6["6. ba-bpmn-architect"]
    S4 --> S7["7. ba-uml-state-activity"]
    S4 --> S8["8. ba-usecase-spec"]
    S5 & S6 & S7 & S8 --> S9["9. ba-spec-reviewer"]
```

| Stage | Skill | English (`skills/en/`) | Tiếng Việt (`skills/vi/`) | Status |
| :--- | :--- | :--- | :--- | :---: |
| **1. Discovery** | `ba-stakeholder-scope` | [EN SKILL](skills/en/ba-stakeholder-scope/SKILL.md) | [VI SKILL](skills/vi/ba-stakeholder-scope/SKILL.md) | ✅ Ready |
| **1. Discovery** | `ba-meeting-minutes` | [EN SKILL](skills/en/ba-meeting-minutes/SKILL.md) | [VI SKILL](skills/vi/ba-meeting-minutes/SKILL.md) | ✅ Ready |
| **2. Analysis** | `ba-brd-writer` | [EN SKILL](skills/en/ba-brd-writer/SKILL.md) | [VI SKILL](skills/vi/ba-brd-writer/SKILL.md) | ✅ Ready |
| **2. Analysis** | `ba-gap-ooa` | Planned | Planned | 🔜 Next |
| **3. Modeling** | `ba-bpmn-architect` | Planned | Planned | 🔜 Next |
| **3. Modeling** | `ba-uml-state-activity` | Planned | Planned | 🔜 Next |
| **3. Modeling** | `ba-usecase-spec` | Planned | Planned | 🔜 Next |
| **4. Backlog & QA** | `ba-user-story` | Planned | Planned | 🔜 Next |
| **4. Backlog & QA** | `ba-spec-reviewer` | Planned | Planned | 🔜 Next |

---

## Quick Installation & Validation

```bash
# Install English skills globally (~/.gemini/config/skills/)
./scripts/install.sh --lang en --global

# Or install Vietnamese skills into a specific project (.agents/skills/)
./scripts/install.sh --lang vi --workspace /path/to/your-project

# Validate all EN & VI skills + parity check
python3 scripts/validate_skills.py
```

Read the full ID conventions and stage quality gates in [`docs/en/METHODOLOGY.md`](docs/en/METHODOLOGY.md).
