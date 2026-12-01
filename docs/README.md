# ITBA Agent Skills — Documentation Index

> Status: v1.0.0 Release · 21 Self-Contained 5-Component Skills × 2 Editions (`skills/en/` & `skills/vi/` = 42 packages) · 5 CSV Knowledge Datasets (96 rules across 10 domains) · Standard: `agentskills.io`

Start at [README.md](../README.md) (English) or [README.vi.md](../README.vi.md) (Tiếng Việt) for installation, live blueprint preview, and quick start.

## Reading Map

| Goal | Document |
| :--- | :--- |
| Overview, architecture & quick start (EN) | [README.md](../README.md) |
| Tổng quan, kiến trúc & cài đặt (VI) | [README.vi.md](../README.vi.md) |
| 5-Component Skill Standard, IDs (`OBJ`→`BR`→`FR`→`SYS`→`UC/US`→`TC`) & Quality Gates (EN) | [docs/en/METHODOLOGY.md](en/METHODOLOGY.md) |
| Chuẩn 5 Thành phần, Quy ước đặt mã & 6 Quality Gates (VI) | [docs/vi/METHODOLOGY.md](vi/METHODOLOGY.md) |
| End-to-end verified eKYC showcase (EN, 8 artifacts) | [brd.md](../examples/ekyc-onboarding/brd.md) · [srs.md](../examples/ekyc-onboarding/srs.md) · [use-cases.md](../examples/ekyc-onboarding/use-cases.md) · [uat-cases.md](../examples/ekyc-onboarding/uat-cases.md) · [lifecycle.puml](../examples/ekyc-onboarding/lifecycle.puml) · [erd.puml](../examples/ekyc-onboarding/erd.puml) · [api-sequence.puml](../examples/ekyc-onboarding/api-sequence.puml) · [process.drawio](../examples/ekyc-onboarding/process.drawio) |
| End-to-end verified Clinic Booking showcase (VI, 5 artifacts) | [brd.md](../examples/dat-lich-phong-kham/brd.md) · [use-cases.md](../examples/dat-lich-phong-kham/use-cases.md) · [erd.puml](../examples/dat-lich-phong-kham/erd.puml) · [lifecycle.puml](../examples/dat-lich-phong-kham/lifecycle.puml) · [uat-cases.md](../examples/dat-lich-phong-kham/uat-cases.md) |
| Offline BM25 search, blueprint & Word/Excel exporter | [scripts/search.py](../scripts/search.py) · [scripts/ba_blueprint.py](../scripts/ba_blueprint.py) · [scripts/export_office.py](../scripts/export_office.py) |
| Deterministic auditors & validators | [scripts/validate_skills.py](../scripts/validate_skills.py) · [scripts/validate_data.py](../scripts/validate_data.py) · [scripts/validate_triggers.py](../scripts/validate_triggers.py) · [scripts/validate_state_puml.py](../scripts/validate_state_puml.py) · [scripts/validate_erd_puml.py](../scripts/validate_erd_puml.py) · [scripts/validate_sequence_puml.py](../scripts/validate_sequence_puml.py) · [scripts/validate_drawio_xml.py](../scripts/validate_drawio_xml.py) · [scripts/audit_spec_traceability.py](../scripts/audit_spec_traceability.py) |
| Trigger disambiguation benchmark | [evals/trigger-evals.json](../evals/trigger-evals.json) |
| Multi-platform installers & manifest | [scripts/install.sh](../scripts/install.sh) · [scripts/install.ps1](../scripts/install.ps1) · [skill.json](../skill.json) |
| Automated unit tests | [tests/test_validate_skills.py](../tests/test_validate_skills.py) · [tests/test_validators.py](../tests/test_validators.py) · [tests/test_skill_validators.py](../tests/test_skill_validators.py) · [tests/test_knowledge_engine.py](../tests/test_knowledge_engine.py) |

## Verification Commands

Run from the repository root:

```bash
python3 scripts/validate_skills.py
python3 scripts/validate_data.py
python3 scripts/validate_state_puml.py examples/ekyc-onboarding/lifecycle.puml
python3 scripts/validate_erd_puml.py examples/ekyc-onboarding/erd.puml
python3 scripts/validate_sequence_puml.py examples/ekyc-onboarding/api-sequence.puml
python3 scripts/validate_drawio_xml.py examples/ekyc-onboarding/process.drawio
python3 scripts/audit_spec_traceability.py examples/ekyc-onboarding/ --require-tc
python3 -m unittest discover -s tests -v
```
