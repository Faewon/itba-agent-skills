# ITBA Agent Skills — Documentation Index

> Status: v2.0 Complete · 9 Atomic Skills × 2 Editions (`skills/en/` & `skills/vi/`) · 5 CSV Knowledge Datasets (62 rules) · Standard: `agentskills.io`

Start at [README.md](../README.md) (English) or [README.vi.md](../README.vi.md) (Tiếng Việt) for installation, live blueprint preview, and quick start.

## Reading Map

| Goal | Document |
| :--- | :--- |
| Overview, architecture & quick start (EN) | [README.md](../README.md) |
| Tổng quan, kiến trúc & cài đặt (VI) | [README.vi.md](../README.vi.md) |
| Standard IDs (`BR`/`FR`/`NFR`/`UC`/`US`) & Quality Gates (EN) | [docs/en/METHODOLOGY.md](en/METHODOLOGY.md) |
| Quy chuẩn đặt mã & Quality Gates (VI) | [docs/vi/METHODOLOGY.md](vi/METHODOLOGY.md) |
| End-to-end verified eKYC showcase | [examples/ekyc-onboarding/brd.md](../examples/ekyc-onboarding/brd.md) · [use-cases.md](../examples/ekyc-onboarding/use-cases.md) · [lifecycle.puml](../examples/ekyc-onboarding/lifecycle.puml) · [process.drawio](../examples/ekyc-onboarding/process.drawio) |
| Offline BM25 search & blueprint engine | [scripts/search.py](../scripts/search.py) · [scripts/ba_blueprint.py](../scripts/ba_blueprint.py) |
| Deterministic auditors & validators | [scripts/validate_skills.py](../scripts/validate_skills.py) · [scripts/validate_data.py](../scripts/validate_data.py) · [scripts/validate_state_puml.py](../scripts/validate_state_puml.py) · [scripts/validate_drawio_xml.py](../scripts/validate_drawio_xml.py) · [scripts/audit_spec_traceability.py](../scripts/audit_spec_traceability.py) |
| Multi-platform installer & manifest | [scripts/install.sh](../scripts/install.sh) · [skill.json](../skill.json) |
| Automated unit tests | [tests/test_validate_skills.py](../tests/test_validate_skills.py) · [tests/test_validators.py](../tests/test_validators.py) · [tests/test_knowledge_engine.py](../tests/test_knowledge_engine.py) |

## Verification Commands

Run from the repository root:

```bash
python3 scripts/validate_skills.py
python3 scripts/validate_data.py
python3 scripts/validate_state_puml.py examples/ekyc-onboarding/lifecycle.puml
python3 scripts/validate_drawio_xml.py examples/ekyc-onboarding/process.drawio
python3 scripts/audit_spec_traceability.py examples/ekyc-onboarding/
python3 -m unittest discover -s tests -v
```
