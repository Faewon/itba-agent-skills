import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from ba_blueprint import build_blueprint  # noqa: E402
from search import bm25_search, tokenize  # noqa: E402
from validate_data import validate_all_data  # noqa: E402
from validate_triggers import evaluate_triggers  # noqa: E402


class TestKnowledgeEngine(unittest.TestCase):
    def test_csv_knowledge_base_is_valid(self) -> None:
        total_rows, errors = validate_all_data()
        self.assertEqual(errors, [])
        self.assertGreaterEqual(total_rows, 250)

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
        self.assertGreaterEqual(total, 124)


    def test_cjk_tokenization_supports_chinese_and_japanese(self) -> None:
        zh_tokens = tokenize("编写业务需求文档BRD")
        self.assertIn("业务", zh_tokens)
        self.assertIn("brd", zh_tokens)
        ja_tokens = tokenize("要件定義書BRDを作成")
        self.assertIn("要件", ja_tokens)
        self.assertIn("brd", ja_tokens)

    def test_babok_v3_domains_and_perspective_blueprint(self) -> None:
        t_hits = bm25_search("balanced scorecard", domain="techniques", top_k=2)
        self.assertTrue(t_hits)
        self.assertEqual(t_hits[0]["data"]["id"], "10.3")

        k_hits = bm25_search("assess enterprise limitations", domain="tasks", top_k=2)
        self.assertTrue(k_hits)
        self.assertEqual(k_hits[0]["data"]["id"], "8.4")

        c_hits = bm25_search("systems thinking", domain="competencies", top_k=2)
        self.assertTrue(c_hits)
        self.assertEqual(c_hits[0]["data"]["id"], "9.1.5")

        p_hits = bm25_search("business process management", domain="perspectives", top_k=1)
        self.assertTrue(p_hits)
        self.assertEqual(p_hits[0]["data"]["slug"], "bpm")

        ascii_box, md_doc = build_blueprint("online eKYC banking", project_name="ABC Bank", perspective="agile")
        self.assertIn("BABOK v3 PERSPECTIVE: The Agile Perspective", ascii_box)
        self.assertIn("TOP BABOK v3 TECHNIQUES:", ascii_box)
        self.assertIn("## 0. BACCM Framing", md_doc)


if __name__ == "__main__":
    unittest.main()
