import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from ba_blueprint import build_blueprint  # noqa: E402
from search import bm25_search  # noqa: E402
from validate_data import validate_all_data  # noqa: E402
from validate_triggers import evaluate_triggers  # noqa: E402


class TestKnowledgeEngine(unittest.TestCase):
    def test_csv_knowledge_base_is_valid(self) -> None:
        total_rows, errors = validate_all_data()
        self.assertEqual(errors, [])
        self.assertGreaterEqual(total_rows, 50)

    def test_bm25_search_english_and_vietnamese_diacritics(self) -> None:
        en_hits = bm25_search("ekyc banking onboarding", domain="domains", top_k=2)
        self.assertTrue(en_hits)
        self.assertEqual(en_hits[0]["data"]["id"], "DOM-01")

        vi_hits = bm25_search("đặt lịch phòng khám bác sĩ", domain="domains", top_k=2)
        self.assertTrue(vi_hits)
        self.assertEqual(vi_hits[0]["data"]["id"], "DOM-05")

    def test_blueprint_generation_and_persistence(self) -> None:
        ascii_box, md_doc = build_blueprint("online eKYC banking", project_name="ABC Bank eKYC")
        self.assertIn("ITBA MASTER BLUEPRINT: ABC BANK EKYC", ascii_box)
        self.assertIn("QUANTIFIED NFR TARGETS:", ascii_box)
        self.assertIn("ANTI-PATTERNS TO AVOID:", ascii_box)
        self.assertIn("RECOMMENDED SKILL PIPELINE:", ascii_box)
        self.assertIn("# ITBA Master Blueprint — ABC Bank eKYC", md_doc)
        self.assertIn("## 7. Recommended ITBA Skill Pipeline", md_doc)

        with tempfile.TemporaryDirectory() as tmp:
            out_file = Path(tmp) / "MASTER.md"
            out_file.write_text(md_doc, encoding="utf-8")
            self.assertTrue(out_file.exists())

    def test_trigger_disambiguation_evals_achieve_100_percent(self) -> None:
        passed, total, errors = evaluate_triggers()
        self.assertEqual(errors, [])
        self.assertEqual(passed, total)
        self.assertGreaterEqual(total, 38)


if __name__ == "__main__":
    unittest.main()
