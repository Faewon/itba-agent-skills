# ITBA Agent Skills — Documentation Index

> Status: Active · Editions: English (`skills/en/`) & Tiếng Việt (`skills/vi/`) · Standard: `agentskills.io`

Start at [README.md](../README.md) (English) or [README.vi.md](../README.vi.md) (Tiếng Việt) for installation and quick start. Use this index to navigate methodology specs, skill packages, and validation checks.

## Reading Map

| Goal | Document |
| :--- | :--- |
| Overview, architecture & quick start (EN) | [README.md](../README.md) |
| Tổng quan, kiến trúc & cài đặt (VI) | [README.vi.md](../README.vi.md) |
| Standard IDs (`BR`/`FR`/`NFR`/`UC`) & Quality Gates (EN) | [docs/en/METHODOLOGY.md](en/METHODOLOGY.md) |
| Quy chuẩn đặt mã & Quality Gates (VI) | [docs/vi/METHODOLOGY.md](vi/METHODOLOGY.md) |
| Skill schema & EN ↔ VI parity validator | [scripts/validate_skills.py](../scripts/validate_skills.py) |
| PlantUML State Diagram graph auditor | [scripts/validate_state_puml.py](../scripts/validate_state_puml.py) |
| Draw.io (`mxGraphModel`) XML validator | [scripts/validate_drawio_xml.py](../scripts/validate_drawio_xml.py) |
| Global / workspace installer | [scripts/install.sh](../scripts/install.sh) |
| Automated unit & link tests | [tests/test_validate_skills.py](../tests/test_validate_skills.py) · [tests/test_validators.py](../tests/test_validators.py) |

## Repository Conventions

1. **EN ↔ VI Lockstep Parity:** Every skill added under `skills/en/<name>/` must ship an equivalent native skill under `skills/vi/<name>/`. CI fails on parity drift.
2. **Progressive Disclosure:** Keep `SKILL.md` focused (`<= 500` lines); store long checklists, worked examples, and templates in `references/` and `assets/`.
3. **Zero Hallucination:** Every skill must include an explicit `Anti-Patterns` section and require `[TO BE CONFIRMED]` / `[CẦN XÁC NHẬN]` markers when factual inputs are missing.

## Verification Commands

Run from the repository root:

```bash
python3 scripts/validate_skills.py
python3 -m unittest discover -s tests -v
```
