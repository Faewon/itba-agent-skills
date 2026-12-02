import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"


class TestAllEmbeddedSkillValidators(unittest.TestCase):
    def test_shared_root_and_embedded_scripts_have_zero_drift(self) -> None:
        shared = [
            ("validate_drawio_xml.py", "ba-bpmn-architect"),
            ("validate_state_puml.py", "ba-uml-state-activity"),
            ("validate_erd_puml.py", "ba-erd-data-model"),
            ("validate_sequence_puml.py", "ba-api-integration-spec"),
            ("audit_spec_traceability.py", "ba-spec-reviewer"),
        ]
        for script_name, skill_name in shared:
            root_txt = (ROOT / "scripts" / script_name).read_text(encoding="utf-8")
            for lang in ("en", "vi", "zh", "ja"):
                emb = SKILLS / lang / skill_name / "scripts" / script_name
                self.assertEqual(
                    root_txt,
                    emb.read_text(encoding="utf-8"),
                    msg=f"Script drift detected between scripts/{script_name} and {emb.relative_to(ROOT)}",
                )

    def test_all_124_skill_validators_pass_on_own_templates(self) -> None:
        checked = 0
        for lang in ("en", "vi", "zh", "ja"):
            for sdir in sorted((SKILLS / lang).iterdir()):
                if not sdir.is_dir():
                    continue
                scripts = sorted((sdir / "scripts").glob("*.py"))
                templates = sorted((sdir / "templates").iterdir())
                for sc in scripts:
                    help_out = subprocess.run(
                        [sys.executable, str(sc), "--help"],
                        capture_output=True,
                        text=True,
                        check=False,
                    ).stdout
                    for t in templates:
                        if t.suffix not in (".md", ".puml", ".drawio", ".sql", ".html"):
                            continue
                        if sc.name == "validate_erd_puml.py" and t.suffix != ".puml":
                            continue
                        if sc.name == "validate_sequence_puml.py" and t.suffix != ".puml":
                            continue
                        if sc.name == "validate_state_puml.py" and t.name != "state-template.puml":
                            continue
                        if sc.name == "validate_drawio_xml.py" and t.suffix != ".drawio":
                            continue
                        if sc.name == "validate_usecase_spec.py" and t.suffix != ".md":
                            continue
                        if sc.name == "validate_wireframe_html.py" and t.suffix != ".html":
                            continue

                        cmd = [sys.executable, str(sc), str(t)]
                        if "--allow-tbc" in help_out:
                            cmd.append("--allow-tbc")
                        res = subprocess.run(cmd, capture_output=True, text=True, check=False)
                        self.assertEqual(
                            res.returncode,
                            0,
                            msg=(
                                f"Validator {sc.relative_to(ROOT)} failed on {t.relative_to(ROOT)}:\n"
                                f"STDOUT:\n{res.stdout}\nSTDERR:\n{res.stderr}"
                            ),
                        )
                        checked += 1
        self.assertGreaterEqual(checked, 124)

    def _run_negative(self, skill: str, script: str, filename: str, content: str) -> subprocess.CompletedProcess:
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / filename
            target.write_text(content, encoding="utf-8")
            sc = SKILLS / "en" / skill / "scripts" / script
            return subprocess.run(
                [sys.executable, str(sc), str(target)],
                capture_output=True,
                text=True,
                check=False,
            )

    def test_negative_brd_catches_vague_nfr_and_must_inflation(self) -> None:
        bad_brd = """# BRD
## Objectives
- OBJ-01: Launch app
## Business Rules
- BR-01: Age >= 18
## Functional Requirements
| FR ID | Channel | Requirement | Priority |
| FR-01 | App | Feature 1 | Must |
| FR-02 | App | Feature 2 | Must |
| FR-03 | App | Feature 3 | Must |
| FR-04 | App | Feature 4 | Must |
## Non-Functional Requirements
- NFR-01: System must be fast and user-friendly.
"""
        res = self._run_negative("ba-brd-writer", "validate_brd.py", "bad-brd.md", bad_brd)
        self.assertEqual(res.returncode, 1)

    def test_negative_rbac_catches_maker_checker_sod_conflict(self) -> None:
        bad_rbac = """# RBAC & Audit Spec
## RBAC Matrix
| Role | Resource | Create / Initiate | Read | Approve / Authorize |
| :--- | :--- | :-: | :-: | :-: |
| Ops Officer | High-Value Wire Payout | Yes | Yes | Yes |
"""
        res = self._run_negative("ba-rbac-audit-spec", "validate_rbac_matrix.py", "bad-rbac.md", bad_rbac)
        self.assertEqual(res.returncode, 1)

    def test_negative_sql_catches_unbounded_select_star_and_missing_join_on(self) -> None:
        bad_sql = "SELECT * FROM transactions JOIN accounts WHERE transactions.status = 'OK';\n"
        res = self._run_negative("ba-sql-analytics-report", "validate_sql_and_report.py", "bad.sql", bad_sql)
        self.assertEqual(res.returncode, 1)
        self.assertIn("JOIN", res.stdout)

    def test_negative_mom_catches_vague_deadline(self) -> None:
        bad_mom = """# Meeting Minutes
## Decisions
- DEC-01: Build web first
## Action Items
| ID | Task | Owner | Deadline |
| ACT-01 | Send API doc | Nam | ASAP |
"""
        res = self._run_negative("ba-meeting-minutes", "validate_mom.py", "bad-mom.md", bad_mom)
        self.assertEqual(res.returncode, 1)

    def test_negative_uat_catches_missing_negative_tests_and_untested_fr(self) -> None:
        bad_uat = """# UAT Suite
## Entry Criteria
SIT done.
## Exit Criteria
All pass.
## Test Cases
| TC-01 | Happy Path | FR-01 | Works |
Also mentions FR-02 without a TC row.
"""
        res = self._run_negative("ba-uat-test-suite", "validate_uat_coverage.py", "bad-uat.md", bad_uat)
        self.assertEqual(res.returncode, 1)
        self.assertIn("FR-02", res.stdout)

    def test_negative_cr_catches_missing_layers_and_ccb(self) -> None:
        bad_cr = """# Change Request CR-01
Change the button color from blue to green.
"""
        res = self._run_negative("ba-change-request-impact", "validate_cr_impact.py", "bad-cr.md", bad_cr)
        self.assertEqual(res.returncode, 1)

    def test_negative_migration_catches_missing_rollback_and_sum(self) -> None:
        bad_mig = """# Migration Scope
Move active rows to new DB.
## Data Mapping
| MAP-01 | src.id | dst.id |
"""
        res = self._run_negative("ba-data-migration-cutover", "validate_migration_plan.py", "bad-mig.md", bad_mig)
        self.assertEqual(res.returncode, 1)

    def test_negative_orchestrator_blocks_ready_for_dev_when_gate_pending(self) -> None:
        bad_master = """# MASTER
- Selected Track: Track A
- Overall Status: READY_FOR_DEV
| Gate 1 | a.md | PENDING |
| Gate 2 | b.md | DONE |
| Gate 3 | c.md | DONE |
| Gate 4 | d.md | DONE |
| Gate 5 | e.md | N/A |
| Gate 6 | f.md | PENDING |
"""
        res = self._run_negative("ba-project-orchestrator", "validate_master_tracker.py", "MASTER.md", bad_master)
        self.assertEqual(res.returncode, 1)

    def test_negative_wireframe_catches_cdn_and_missing_states(self) -> None:
        bad_html = '<!DOCTYPE html><html><head><script src="https://cdn.jsdelivr.net/npm/x"></script></head><body>SCR-01<div data-state="success"></div></body></html>'
        res = self._run_negative("ba-wireframe-prototype", "validate_wireframe_html.py", "bad.html", bad_html)
        self.assertEqual(res.returncode, 1)

    def test_negative_babok_ba_plan_catches_missing_approach(self) -> None:
        res = self._run_negative("ba-planning-governance", "validate_ba_plan.py", "bad-plan.md", "# BA Plan\nWe will talk to users.\n")
        self.assertEqual(res.returncode, 1)

    def test_negative_babok_strategy_catches_missing_baccm_and_trn(self) -> None:
        res = self._run_negative("ba-strategy-analysis", "validate_strategy_analysis.py", "bad-strat.md", "# Strategy\nBuild an app.\n")
        self.assertEqual(res.returncode, 1)

    def test_negative_babok_risk_catches_bad_exposure_math_and_treatment(self) -> None:
        bad_risk = """# Risk Register
Risk Tolerance: Risk-Averse
| Risk ID | Description | Likelihood | Impact | Exposure | Treatment | Owner |
| :-: | :--- | :-: | :-: | :-: | :-: | :--- |
| RSK-01 | Outage | 4 | 5 | 99 | Ignore | |
"""
        res = self._run_negative("ba-risk-analysis", "validate_risk_register.py", "bad-risk.md", bad_risk)
        self.assertEqual(res.returncode, 1)

    def test_negative_babok_business_case_catches_bad_weights_and_missing_npv(self) -> None:
        bad_bc = """# Business Case
- OPT-01: Build custom app.
| Criterion | Weight (%) | OPT-01 |
| :--- | :-: | :-: |
| Fit | 40% | 5 |
"""
        res = self._run_negative("ba-business-case-value", "validate_business_case.py", "bad-bc.md", bad_bc)
        self.assertEqual(res.returncode, 1)

    def test_negative_babok_dmn_catches_missing_hit_policy(self) -> None:
        bad_dmn = "# Rules\n- BR-01: Reject underage.\n"
        res = self._run_negative("ba-decision-rules-model", "validate_decision_rules.py", "bad-dmn.md", bad_dmn)
        self.assertEqual(res.returncode, 1)

    def test_negative_babok_solution_eval_catches_missing_enterprise_limitations(self) -> None:
        bad_se = "# Eval\nKPI-01 Financial Target 10 Actual 8 Variance -2\nSLIM-01 bug.\n"
        res = self._run_negative("ba-solution-evaluation", "validate_solution_eval.py", "bad-se.md", bad_se)
        self.assertEqual(res.returncode, 1)

    def test_negative_ai_agent_spec_catches_unquantified_spec(self) -> None:
        res = self._run_negative("ba-ai-agent-requirements", "validate_ai_agent_spec.py", "bad-ai.md", "# AI Bot\nMake it smart.\n")
        self.assertEqual(res.returncode, 1)

    def test_negative_privacy_compliance_catches_missing_dpia_and_pii(self) -> None:
        res = self._run_negative("ba-compliance-privacy-spec", "validate_privacy_compliance.py", "bad-priv.md", "# Privacy\nKeep data safe.\n")
        self.assertEqual(res.returncode, 1)

    def test_negative_event_spec_catches_missing_outbox_and_dlq(self) -> None:
        res = self._run_negative("ba-event-architecture-spec", "validate_event_spec.py", "bad-ev.md", "# Events\nSend JSON to Kafka.\n")
        self.assertEqual(res.returncode, 1)

    def test_negative_release_readiness_catches_missing_canary_and_sla(self) -> None:
        res = self._run_negative("ba-release-readiness-training", "validate_release_readiness.py", "bad-rel.md", "# Launch\nDeploy Friday.\n")
        self.assertEqual(res.returncode, 1)


if __name__ == "__main__":
    unittest.main()
