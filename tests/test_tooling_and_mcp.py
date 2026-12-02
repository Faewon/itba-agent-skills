import csv
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class TestToolingMcpAndShowcases(unittest.TestCase):
    def test_export_backlog_jira_and_ado(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            jira_csv = Path(tmp) / "jira.csv"
            ado_csv = Path(tmp) / "ado.csv"
            r1 = subprocess.run(
                [sys.executable, str(ROOT / "scripts" / "export_backlog.py"), str(ROOT / "examples" / "ekyc-onboarding"), "--format", "jira", "-o", str(jira_csv)],
                capture_output=True, text=True, check=False,
            )
            self.assertEqual(r1.returncode, 0, msg=r1.stdout + r1.stderr)
            with jira_csv.open(encoding="utf-8", newline="") as fh:
                rows = list(csv.reader(fh))
            self.assertEqual(rows[0][0], "Issue Type")
            self.assertGreaterEqual(len(rows), 5)

            r2 = subprocess.run(
                [sys.executable, str(ROOT / "scripts" / "export_backlog.py"), str(ROOT / "skills" / "en" / "ba-user-story" / "templates" / "user-story-backlog-template.md"), "--format", "ado", "-o", str(ado_csv)],
                capture_output=True, text=True, check=False,
            )
            self.assertEqual(r2.returncode, 0, msg=r2.stdout + r2.stderr)
            with ado_csv.open(encoding="utf-8", newline="") as fh:
                ado_rows = list(csv.reader(fh))
            self.assertEqual(ado_rows[0][0], "Work Item Type")
            self.assertGreaterEqual(len(ado_rows), 2)

    def test_generate_rtm_md_csv_html_zero_cdn(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            md_p = Path(tmp) / "rtm.md"
            csv_p = Path(tmp) / "rtm.csv"
            html_p = Path(tmp) / "rtm.html"
            res = subprocess.run(
                [sys.executable, str(ROOT / "scripts" / "generate_rtm.py"), str(ROOT / "examples" / "ekyc-onboarding"), "--md", str(md_p), "--csv", str(csv_p), "--html", str(html_p)],
                capture_output=True, text=True, check=False,
            )
            self.assertEqual(res.returncode, 0, msg=res.stdout + res.stderr)
            self.assertIn("100.0%", md_p.read_text(encoding="utf-8"))
            self.assertTrue(csv_p.exists() and len(csv_p.read_text(encoding="utf-8").splitlines()) >= 4)
            html_txt = html_p.read_text(encoding="utf-8")
            self.assertNotIn("http://", html_txt)
            self.assertNotIn("https://", html_txt)

    def test_export_html_portal_offline_zero_cdn(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            portal = Path(tmp) / "portal.html"
            res = subprocess.run(
                [sys.executable, str(ROOT / "scripts" / "export_html_portal.py"), str(ROOT / "examples" / "ekyc-onboarding"), "-o", str(portal), "--title", "eKYC Portal"],
                capture_output=True, text=True, check=False,
            )
            self.assertEqual(res.returncode, 0, msg=res.stdout + res.stderr)
            txt = portal.read_text(encoding="utf-8")
            self.assertIn("RTM Dashboard", txt)
            self.assertIn("brd.md", txt)
            self.assertNotIn("<script src=", txt)
            self.assertNotIn("<link ", txt)

    def test_mcp_server_self_test_and_stdio_jsonrpc(self) -> None:
        r_self = subprocess.run(
            [sys.executable, str(ROOT / "mcp" / "itba_mcp_server.py"), "--self-test"],
            capture_output=True, text=True, check=False,
        )
        self.assertEqual(r_self.returncode, 0, msg=r_self.stdout + r_self.stderr)

        reqs = "\n".join(
            [
                json.dumps({"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}}),
                json.dumps({"jsonrpc": "2.0", "id": 2, "method": "tools/list", "params": {}}),
                json.dumps({"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "list_skills", "arguments": {"lang": "en"}}}),
            ]
        ) + "\n"
        r_io = subprocess.run(
            [sys.executable, str(ROOT / "mcp" / "itba_mcp_server.py")],
            input=reqs, capture_output=True, text=True, check=False,
        )
        self.assertEqual(r_io.returncode, 0, msg=r_io.stderr)
        lines = [json.loads(ln) for ln in r_io.stdout.strip().splitlines()]
        self.assertEqual(len(lines), 3)
        self.assertEqual(lines[0]["result"]["serverInfo"]["name"], "itba-agent-skills")
        self.assertEqual(len(lines[1]["result"]["tools"]), 5)
        skills = json.loads(lines[2]["result"]["content"][0]["text"])
        self.assertGreaterEqual(len(skills), 31)

    def test_build_docs_site_generates_zero_cdn_catalog(self) -> None:
        res = subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "build_docs_site.py")],
            capture_output=True, text=True, check=False,
        )
        self.assertEqual(res.returncode, 0, msg=res.stdout + res.stderr)
        site = (ROOT / "docs" / "index.html").read_text(encoding="utf-8")
        self.assertIn("ba-ai-agent-requirements", site)
        self.assertIn("ba-release-readiness-training", site)
        self.assertNotIn("<script src=", site)
        self.assertNotIn("<link ", site)

    def test_multilingual_showcases_vi_zh_ja_pass_all_auditors(self) -> None:
        cmds = [
            [sys.executable, str(ROOT / "skills" / "vi" / "ba-strategy-analysis" / "scripts" / "validate_strategy_analysis.py"), str(ROOT / "examples" / "dat-lich-phong-kham" / "strategy-analysis.md")],
            [sys.executable, str(ROOT / "skills" / "vi" / "ba-business-case-value" / "scripts" / "validate_business_case.py"), str(ROOT / "examples" / "dat-lich-phong-kham" / "business-case.md")],
            [sys.executable, str(ROOT / "skills" / "vi" / "ba-solution-evaluation" / "scripts" / "validate_solution_eval.py"), str(ROOT / "examples" / "dat-lich-phong-kham" / "solution-evaluation.md")],
            [sys.executable, str(ROOT / "scripts" / "validate_erd_puml.py"), str(ROOT / "examples" / "zh-ecommerce-order" / "erd.puml")],
            [sys.executable, str(ROOT / "scripts" / "validate_state_puml.py"), str(ROOT / "examples" / "zh-ecommerce-order" / "lifecycle.puml")],
            [sys.executable, str(ROOT / "scripts" / "audit_spec_traceability.py"), str(ROOT / "examples" / "zh-ecommerce-order"), "--require-tc"],
            [sys.executable, str(ROOT / "scripts" / "validate_erd_puml.py"), str(ROOT / "examples" / "ja-expense-approval" / "erd.puml")],
            [sys.executable, str(ROOT / "scripts" / "validate_state_puml.py"), str(ROOT / "examples" / "ja-expense-approval" / "lifecycle.puml")],
            [sys.executable, str(ROOT / "scripts" / "audit_spec_traceability.py"), str(ROOT / "examples" / "ja-expense-approval"), "--require-tc"],
        ]
        for cmd in cmds:
            r = subprocess.run(cmd, capture_output=True, text=True, check=False)
            self.assertEqual(r.returncode, 0, msg=f"Command failed: {cmd}\n{r.stdout}\n{r.stderr}")


if __name__ == "__main__":
    unittest.main()
