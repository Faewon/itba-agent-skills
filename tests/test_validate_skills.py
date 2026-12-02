import re
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LINK_RE = re.compile(r"\]\(([^)]+)\)")


class TestRepositoryIntegrity(unittest.TestCase):
    def test_validate_skills_script_passes_all_124_five_component_packages(self) -> None:
        result = subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "validate_skills.py")],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(
            result.returncode,
            0,
            msg=f"validate_skills.py failed:\nSTDOUT:\n{result.stdout}\nSTDERR:\n{result.stderr}",
        )
        self.assertIn("EN/VI/ZH/JA 5-component parity (31 skills x 4 languages matched)", result.stdout)
        self.assertIn("Checked 124 skills across en, vi, zh, ja | Errors: 0", result.stdout)

    def test_markdown_local_links_resolve(self) -> None:
        md_files = [
            ROOT / "README.md",
            ROOT / "README.vi.md",
            ROOT / "README.zh.md",
            ROOT / "README.ja.md",
            ROOT / "CHANGELOG.md",
            ROOT / "CONTRIBUTING.md",
            ROOT / "SECURITY.md",
            ROOT / "CODE_OF_CONDUCT.md",
            ROOT / "mcp" / "README.md",
            ROOT / "docs" / "README.md",
            ROOT / "docs" / "en" / "METHODOLOGY.md",
            ROOT / "docs" / "en" / "BABOK-V3-COVERAGE-MATRIX.md",
            ROOT / "docs" / "vi" / "METHODOLOGY.md",
            ROOT / "docs" / "zh" / "METHODOLOGY.md",
            ROOT / "docs" / "ja" / "METHODOLOGY.md",
        ]
        for md_path in md_files:
            text = md_path.read_text(encoding="utf-8")
            for raw_link in LINK_RE.findall(text):
                if raw_link.startswith(("http://", "https://", "mailto:", "#")):
                    continue
                target_part = raw_link.split("#", 1)[0]
                if not target_part:
                    continue
                resolved = (md_path.parent / target_part).resolve()
                self.assertTrue(
                    resolved.exists(),
                    msg=f"Broken local link '{raw_link}' in {md_path.relative_to(ROOT)}",
                )

    def test_banner_asset_exists(self) -> None:
        self.assertTrue((ROOT / "assets" / "banner.png").exists())


if __name__ == "__main__":
    unittest.main()
