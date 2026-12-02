# Contributing to ITBA Agent Skills

Thank you for contributing to **`itba-agent-skills`**! To keep every skill portable, multilingual (EN/VI/ZH/JA), and CI-verified, please follow the guidelines below.

---

## 1. Mandatory 5-Component Skill Structure

Every skill MUST exist in **all 4 language directories** (`skills/en/<skill-name>/`, `skills/vi/<skill-name>/`, `skills/zh/<skill-name>/`, and `skills/ja/<skill-name>/`) with matching filenames across `scripts/`, `assets/`, and `templates/`:

```text
<skill-name>/
├── SKILL.md       # Required: YAML frontmatter (name, description, license, compatibility, metadata) <= 500 lines
├── scripts/       # Zero-dependency Python 3 validator supporting --help and exit codes 0/1
├── references/    # On-demand guides, rubrics, and worked examples (1-level deep only)
├── assets/        # Static JSON schemas / configs (every .json must parse cleanly)
└── templates/     # Clean boilerplate / output templates (.md, .puml, .drawio, .yaml, .sql, .html)
```

### Content Guardrails
- Keep `SKILL.md` under `500` lines and include an `Anti-Patterns` section plus Negative Routing (`When NOT to Use`).
- Never hallucinate numbers, SLAs, or policies: instruct agents to emit `[TO BE CONFIRMED]` (EN), `[CẦN XÁC NHẬN]` (VI), `[待确认]` (ZH), or `[要確認]` (JA).
- Add at least 4 prompts (1 EN + 1 VI + 1 ZH + 1 JA) to [evals/trigger-evals.json](evals/trigger-evals.json) whenever adding a new skill.
- When editing `data/*.csv`, always wrap fields containing commas in RFC-4180 double quotes (`"..."`).

---

## 2. Local Verification Checklist Before Opening a PR

Run the full verification suite from the repository root and confirm `0` errors:

```bash
python3 scripts/validate_skills.py
python3 scripts/validate_data.py
python3 scripts/validate_triggers.py
python3 -m unittest discover -s tests -v
```
