# Contributing to ITBA Agent Skills

Thank you for contributing to **`itba-agent-skills`**! To keep every skill portable, bilingual, and CI-verified, please follow the guidelines below.

---

## 1. Mandatory 5-Component Skill Structure

Every skill MUST exist in **both** `skills/en/<skill-name>/` and `skills/vi/<skill-name>/` with matching filenames across `scripts/`, `references/`, `assets/`, and `templates/`:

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
- Never hallucinate numbers, SLAs, or policies: instruct agents to emit `[TO BE CONFIRMED]` (EN) or `[CẦN XÁC NHẬN]` (VI).
- Add at least 2 prompts (1 EN + 1 VI) to [evals/trigger-evals.json](evals/trigger-evals.json) whenever adding a new skill.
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
