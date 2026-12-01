# itba-agent-skills

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

**Language:** **English** | [Tiếng Việt](README.vi.md)

Bilingual (English and Vietnamese) Agent Skills for IT Business Analysts (ITBA) and Business Analysts (BA) packaged in the open `agentskills.io` `SKILL.md` format. Each skill pairs step-by-step analysis rules with anti-hallucination guardrails (`[TO BE CONFIRMED]`), checklists, templates, and worked examples so AI coding agents produce consistent BA artifacts.

## Requirements

- `bash` (to run `scripts/install.sh`)
- Python 3.10+ (standard library only, to run `scripts/validate_skills.py`)
- An agent harness that loads `SKILL.md` directories (e.g., Antigravity, Gemini CLI, Claude Code, Cursor, GitHub Copilot, or OpenAI Codex)

## Installation

Clone the repository and install either the English (`en`, default) or Vietnamese (`vi`) edition:

```bash
git clone https://github.com/Faewon/itba-agent-skills.git
cd itba-agent-skills

# Install English skills globally into ~/.gemini/config/skills/
./scripts/install.sh --lang en --global

# Or install Vietnamese skills into a project workspace (<project>/.agents/skills/)
./scripts/install.sh --lang vi --workspace /path/to/your-project
```

> **Note:** `scripts/install.sh` replaces any existing skill directory in the destination that shares the same name.

## Quick start

After installing, prompt your AI agent with raw project context and let it activate the matching skill:

```text
Analyze stakeholders and define In-Scope vs. Out-of-Scope (App vs. Ops Portal)
for our online eKYC account opening project.
```

To convert raw meeting notes into structured minutes and a client confirmation email:

```text
Create meeting minutes and a confirmation email from these raw discovery notes:
- Discovery call, Medi Clinic, Nov 15, 9:00-10:00 (Lan - Manager, Tu - IT, Hung - BA)
- Phase 1: Web only, Mobile App later
- Online prepayment: Lan undecided
- Tu to check SMS reminder cost by Nov 20; Hung to send draft BRD by Nov 25
```

## What it does

Both `skills/en/` and `skills/vi/` ship the same set of atomic skills in lockstep:

| Skill | Purpose | Included references & assets | EN | VI |
| :--- | :--- | :--- | :---: | :---: |
| `ba-stakeholder-scope` | Power–Interest Matrix (4 quadrants), 10-column Stakeholder Register, and App vs. Ops Portal scope boundaries | 10-column spec, eKYC worked example | [EN](skills/en/ba-stakeholder-scope/SKILL.md) | [VI](skills/vi/ba-stakeholder-scope/SKILL.md) |
| `ba-meeting-minutes` | Structured elicitation MoM separating confirmed decisions (`DEC-xx`), action items, open questions (`OQ-xx`), and confirmation email | MoM & email template, clinic booking worked example | [EN](skills/en/ba-meeting-minutes/SKILL.md) | [VI](skills/vi/ba-meeting-minutes/SKILL.md) |
| `ba-brd-writer` | Traceable BRD (`BR-xx`, `FR-xx`, `NFR-xx`), MoSCoW prioritization, quantified NFRs, and Security/Data Integrity pushback gates | BRD template, NFR/MoSCoW guide, Banking/SaaS/Healthcare guardrails | [EN](skills/en/ba-brd-writer/SKILL.md) | [VI](skills/vi/ba-brd-writer/SKILL.md) |

## Documentation

- [Methodology, ID conventions & Quality Gates (EN)](docs/en/METHODOLOGY.md)
- [Quy chuẩn ITBA, mã định danh & Quality Gates (VI)](docs/vi/METHODOLOGY.md)
- [Tài liệu tiếng Việt (`README.vi.md`)](README.vi.md)

## Testing

Validate YAML frontmatter, Progressive Disclosure line limits (`<= 500` lines), Anti-Patterns sections, relative reference links, and `en` ↔ `vi` parity:

```bash
python3 scripts/validate_skills.py
```

## License

MIT License — see [LICENSE](LICENSE).
