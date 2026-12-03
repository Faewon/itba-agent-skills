import csv
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class TestToolingMcpAndShowcases(unittest.TestCase):
    def test_unified_cli_help_version_and_doctor(self) -> None:
        r_ver = subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "itba.py"), "version"],
            capture_output=True, text=True, check=False,
        )
        self.assertEqual(r_ver.returncode, 0)
        self.assertIn("1.1.0", r_ver.stdout)

        r_help = subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "itba.py"), "--help"],
            capture_output=True, text=True, check=False,
        )
        self.assertEqual(r_help.returncode, 0)
        for cmd in ("search", "blueprint", "portal", "backlog", "wiki", "score", "doctor"):
            self.assertIn(cmd, r_help.stdout)

    def test_windows_bootstrapper_present(self) -> None:
        ps1 = ROOT / "scripts" / "bootstrap.ps1"
        self.assertTrue(ps1.exists())
        txt = ps1.read_text(encoding="utf-8")
        self.assertIn("install.ps1", txt)
        self.assertIn("Expand-Archive", txt)

    def test_npx_node_installer_lists_and_installs_cleanly(self) -> None:
        pkg = json.loads((ROOT / "package.json").read_text(encoding="utf-8"))
        self.assertEqual(pkg["name"], "itba-agent-skills")
        self.assertEqual(pkg["dependencies"], {})

        node_check = subprocess.run(["node", "-v"], capture_output=True, text=True, check=False)
        if node_check.returncode != 0:
            self.skipTest("Node.js not installed in test environment")

        bin_js = str(ROOT / "bin" / "itba-skills.mjs")
        r_list = subprocess.run(["node", bin_js, "--lang", "en", "--list"], capture_output=True, text=True, check=False)
        self.assertEqual(r_list.returncode, 0, msg=r_list.stderr)
        self.assertIn("ba-brd-writer", r_list.stdout)
        self.assertIn("31 skills", r_list.stdout)

        with tempfile.TemporaryDirectory() as tmp:
            r_inst = subprocess.run(
                ["node", bin_js, "--lang", "vi", "--target", "cursor", "--skill", "ba-brd-writer,ba-ai-agent-requirements", "--workspace", tmp],
                capture_output=True, text=True, check=False,
            )
            self.assertEqual(r_inst.returncode, 0, msg=r_inst.stdout + r_inst.stderr)
            installed = Path(tmp) / ".cursor" / "skills" / "ba-brd-writer"
            for comp in ("SKILL.md", "scripts", "references", "assets", "templates"):
                self.assertTrue((installed / comp).exists(), f"Missing component: {comp}")
            self.assertFalse(any(installed.rglob("__pycache__")), "__pycache__ must not be copied")

    def test_export_backlog_all_five_formats(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            jira_csv = Path(tmp) / "jira.csv"
            ado_csv = Path(tmp) / "ado.csv"
            linear_csv = Path(tmp) / "linear.csv"
            gh_json = Path(tmp) / "issues.json"
            checklist_md = Path(tmp) / "backlog.md"

            for fmt, target in (
                ("jira", jira_csv),
                ("linear", linear_csv),
                ("github", gh_json),
                ("checklist", checklist_md),
            ):
                r = subprocess.run(
                    [sys.executable, str(ROOT / "scripts" / "export_backlog.py"), str(ROOT / "examples" / "ekyc-onboarding"), "--format", fmt, "-o", str(target)],
                    capture_output=True, text=True, check=False,
                )
                self.assertEqual(r.returncode, 0, msg=f"{fmt}: {r.stdout}\n{r.stderr}")

            with jira_csv.open(encoding="utf-8", newline="") as fh:
                rows = list(csv.reader(fh))
            self.assertEqual(rows[0][0], "Issue Type")
            self.assertGreaterEqual(len(rows), 5)

            with linear_csv.open(encoding="utf-8", newline="") as fh:
                lrows = list(csv.reader(fh))
            self.assertEqual(lrows[0][:4], ["Title", "Description", "Priority", "Status"])
            self.assertGreaterEqual(len(lrows), 5)

            gh_items = json.loads(gh_json.read_text(encoding="utf-8"))
            self.assertGreaterEqual(len(gh_items), 4)
            self.assertIn("title", gh_items[0])
            self.assertIn("labels", gh_items[0])

            self.assertIn("- [ ]", checklist_md.read_text(encoding="utf-8"))

            r2 = subprocess.run(
                [sys.executable, str(ROOT / "scripts" / "export_backlog.py"), str(ROOT / "skills" / "en" / "ba-user-story" / "templates" / "user-story-backlog-template.md"), "--format", "ado", "-o", str(ado_csv)],
                capture_output=True, text=True, check=False,
            )
            self.assertEqual(r2.returncode, 0, msg=r2.stdout + r2.stderr)
            with ado_csv.open(encoding="utf-8", newline="") as fh:
                ado_rows = list(csv.reader(fh))
            self.assertEqual(ado_rows[0][0], "Work Item Type")
            self.assertGreaterEqual(len(ado_rows), 2)

    def test_export_wiki_confluence_and_notion(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            conf_dir = Path(tmp) / "confluence"
            not_dir = Path(tmp) / "notion"
            r1 = subprocess.run(
                [sys.executable, str(ROOT / "scripts" / "export_wiki.py"), str(ROOT / "examples" / "ai-support-copilot"), "--format", "confluence", "-o", str(conf_dir)],
                capture_output=True, text=True, check=False,
            )
            self.assertEqual(r1.returncode, 0, msg=r1.stdout + r1.stderr)
            self.assertTrue((conf_dir / "_index.xhtml").exists())
            self.assertIn("ac:structured-macro", (conf_dir / "brd.md.xhtml").read_text(encoding="utf-8"))

            r2 = subprocess.run(
                [sys.executable, str(ROOT / "scripts" / "export_wiki.py"), str(ROOT / "examples" / "ai-support-copilot"), "--format", "notion", "-o", str(not_dir)],
                capture_output=True, text=True, check=False,
            )
            self.assertEqual(r2.returncode, 0, msg=r2.stdout + r2.stderr)
            self.assertTrue((not_dir / "README.md").exists())
            self.assertIn("Requirements Traceability Summary", (not_dir / "README.md").read_text(encoding="utf-8"))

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

    def test_export_html_portal_with_badges_and_diff_zero_cdn(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            portal = Path(tmp) / "portal.html"
            res = subprocess.run(
                [
                    sys.executable, str(ROOT / "scripts" / "export_html_portal.py"),
                    str(ROOT / "examples" / "ai-support-copilot"),
                    "--diff-base", str(ROOT / "examples" / "ekyc-onboarding"),
                    "-o", str(portal),
                    "--title", "AI Copilot Portal",
                ],
                capture_output=True, text=True, check=False,
            )
            self.assertEqual(res.returncode, 0, msg=res.stdout + res.stderr)
            txt = portal.read_text(encoding="utf-8")
            self.assertIn("RTM Dashboard", txt)
            self.assertIn("Change Impact Diff", txt)
            self.assertIn("q-badge", txt)
            self.assertIn("ai-agent-spec.md", txt)
            self.assertNotIn("<script src=", txt)
            self.assertNotIn("<link ", txt)

    def test_mcp_server_v11_self_test_and_stdio_jsonrpc(self) -> None:
        r_self = subprocess.run(
            [sys.executable, str(ROOT / "mcp" / "itba_mcp_server.py"), "--self-test"],
            capture_output=True, text=True, check=False,
        )
        self.assertEqual(r_self.returncode, 0, msg=r_self.stdout + r_self.stderr)

        reqs = "\n".join(
            [
                json.dumps({"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}}),
                json.dumps({"jsonrpc": "2.0", "id": 2, "method": "tools/list", "params": {}}),
                json.dumps({"jsonrpc": "2.0", "id": 3, "method": "prompts/list", "params": {}}),
                json.dumps({"jsonrpc": "2.0", "id": 4, "method": "prompts/get", "params": {"name": "kickoff_project", "arguments": {"project_name": "Demo", "domain_query": "ai copilot"}}}),
                json.dumps({"jsonrpc": "2.0", "id": 5, "method": "resources/templates/list", "params": {}}),
                json.dumps({"jsonrpc": "2.0", "id": 6, "method": "resources/read", "params": {"uri": "itba://skills/vi/ba-brd-writer"}}),
                json.dumps({"jsonrpc": "2.0", "id": 7, "method": "tools/call", "params": {"name": "export_backlog", "arguments": {"spec_dir": "examples/ai-support-copilot", "format": "linear"}}}),
            ]
        ) + "\n"
        r_io = subprocess.run(
            [sys.executable, str(ROOT / "mcp" / "itba_mcp_server.py")],
            input=reqs, capture_output=True, text=True, check=False,
        )
        self.assertEqual(r_io.returncode, 0, msg=r_io.stderr)
        lines = [json.loads(ln) for ln in r_io.stdout.strip().splitlines()]
        self.assertEqual(len(lines), 7)
        self.assertEqual(lines[0]["result"]["serverInfo"]["version"], "1.1.0")
        self.assertEqual(len(lines[1]["result"]["tools"]), 8)
        self.assertEqual(len(lines[2]["result"]["prompts"]), 4)
        self.assertIn("ba-project-orchestrator", lines[3]["result"]["messages"][0]["content"]["text"])
        self.assertEqual(len(lines[4]["result"]["resourceTemplates"]), 1)
        self.assertIn("ba-brd-writer", lines[5]["result"]["contents"][0]["text"])
        self.assertIn("Title,Description,Priority,Status", lines[6]["result"]["content"][0]["text"])

    def test_build_docs_site_freshness_and_zero_cdn(self) -> None:
        res = subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "build_docs_site.py"), "--check"],
            capture_output=True, text=True, check=False,
        )
        self.assertEqual(res.returncode, 0, msg=res.stdout + res.stderr)
        site = (ROOT / "docs" / "index.html").read_text(encoding="utf-8")
        self.assertIn("ba-ai-agent-requirements", site)
        self.assertIn("Balanced Scorecard", site)
        self.assertNotIn("<script src=", site)
        self.assertNotIn("<link ", site)

    def test_all_five_showcases_pass_scorecard_and_auditors(self) -> None:
        for showcase in ("ekyc-onboarding", "dat-lich-phong-kham", "zh-ecommerce-order", "ja-expense-approval", "ai-support-copilot"):
            r = subprocess.run(
                [sys.executable, str(ROOT / "scripts" / "score_spec_suite.py"), str(ROOT / "examples" / showcase), "--min-score", "85"],
                capture_output=True, text=True, check=False,
            )
            self.assertEqual(r.returncode, 0, msg=f"Showcase {showcase} failed scorecard:\n{r.stdout}\n{r.stderr}")


if __name__ == "__main__":
    unittest.main()
