#!/usr/bin/env python3
"""Adversarial regression tests verifying deterministic ITBA validators & quality scorecard catch real BA defects."""

from __future__ import annotations

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from score_spec_suite import score_spec_directory  # noqa: E402


def _run_validator(skill_name: str, file_path: Path) -> subprocess.CompletedProcess[str]:
    scripts = sorted((ROOT / "skills" / "en" / skill_name / "scripts").glob("*.py"))
    assert scripts, f"No validator found for {skill_name}"
    return subprocess.run(
        [sys.executable, str(scripts[0]), str(file_path)],
        capture_output=True,
        text=True,
        cwd=str(ROOT),
    )


class TestAdversarialSpecs(unittest.TestCase):
    def test_brd_rejects_vague_nfr_and_moscow_inflation(self) -> None:
        bad_brd = """# BRD
## 1. Business Objectives
- OBJ-01: Launch wallet fast.

## 2. Scope
- In scope: wallet

## 3. Functional Requirements
| ID | Requirement | Priority |
|---|---|---|
| FR-01 | Create wallet | Must |
| FR-02 | Top up wallet | Must |
| FR-03 | Withdraw wallet | Must |

## 4. Business Rules
- BR-01: Must be verified [TO BE CONFIRMED]

## 5. Non-Functional Requirements
- NFR-01: System must be very fast, user-friendly, and completely secure.
"""
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "brd.md"
            p.write_text(bad_brd, encoding="utf-8")
            proc = _run_validator("ba-brd-writer", p)
            self.assertNotEqual(proc.returncode, 0, "Expected BRD validator to reject vague NFR + MoSCoW inflation + TBC")

    def test_erd_rejects_float_money_and_many_to_many(self) -> None:
        bad_erd = """@startuml
entity "Order" as ord {
  * order_id : UUID <<PK>>
  --
  total_amount : FLOAT
}
entity "Product" as prod {
  * product_id : UUID <<PK>>
}
ord }o--o{ prod : contains
@enduml
"""
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "erd.puml"
            p.write_text(bad_erd, encoding="utf-8")
            proc = _run_validator("ba-erd-data-model", p)
            self.assertNotEqual(proc.returncode, 0, "Expected ERD validator to reject FLOAT money and direct M:N")

    def test_state_diagram_rejects_dead_end_state(self) -> None:
        bad_state = """@startuml
[*] --> Draft
Draft --> Submitted
Submitted --> StuckForever
@enduml
"""
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "lifecycle.puml"
            p.write_text(bad_state, encoding="utf-8")
            proc = _run_validator("ba-uml-state-activity", p)
            self.assertNotEqual(proc.returncode, 0, "Expected State validator to reject dead-end state without [*]")

    def test_ai_agent_validator_rejects_missing_guardrails(self) -> None:
        bad_ai = """# AI Agent Spec
## Overview
Just connect GPT to the database and let it answer everything automatically.
"""
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "ai-agent-spec.md"
            p.write_text(bad_ai, encoding="utf-8")
            proc = _run_validator("ba-ai-agent-requirements", p)
            self.assertNotEqual(proc.returncode, 0, "Expected AI Agent validator to reject missing guardrails/evals")

    def test_privacy_validator_rejects_missing_dsar_and_retention(self) -> None:
        bad_privacy = """# Privacy Spec
We store user names and national IDs forever in plaintext logs.
"""
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "privacy-compliance.md"
            p.write_text(bad_privacy, encoding="utf-8")
            proc = _run_validator("ba-compliance-privacy-spec", p)
            self.assertNotEqual(proc.returncode, 0, "Expected Privacy validator to reject missing DSAR/retention/encryption")

    def test_event_validator_rejects_missing_dlq_and_idempotency(self) -> None:
        bad_event = """# Event Spec
Send JSON messages to Kafka whenever an order changes.
"""
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "event-architecture.md"
            p.write_text(bad_event, encoding="utf-8")
            proc = _run_validator("ba-event-architecture-spec", p)
            self.assertNotEqual(proc.returncode, 0, "Expected Event validator to reject missing DLQ/idempotency/schema")

    def test_release_readiness_rejects_missing_rollback(self) -> None:
        bad_orr = """# Release Plan
Deploy on Friday afternoon and hope nothing breaks.
"""
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "release-readiness.md"
            p.write_text(bad_orr, encoding="utf-8")
            proc = _run_validator("ba-release-readiness-training", p)
            self.assertNotEqual(proc.returncode, 0, "Expected ORR validator to reject missing rollback & go/no-go")

    def test_scorecard_penalizes_sloppy_spec_suite(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            d = Path(td)
            (d / "brd.md").write_text(
                "# BRD\n- FR-01: Make system very fast, user-friendly, easy to use, and completely secure.\n"
                "- FR-02: Feature TBD [TO BE CONFIRMED] [TO BE CONFIRMED] [TO BE CONFIRMED]\n",
                encoding="utf-8",
            )
            report = score_spec_directory(d)
            self.assertLess(report["total_score"], 55.0)
            self.assertIn(report["grade"], ("D", "F"))
            self.assertTrue(report["recommendations"])


if __name__ == "__main__":
    unittest.main()
