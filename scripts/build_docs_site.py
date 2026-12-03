#!/usr/bin/env python3
"""
Static GitHub Pages Interactive Catalog Generator (Zero External CDN).

Reads live metadata from skill.json, skills/{en,vi,zh,ja}/*/SKILL.md, and
data/*.csv and writes a single self-contained offline HTML site to docs/index.html.

Usage:
  python3 scripts/build_docs_site.py
  python3 scripts/build_docs_site.py -o docs/index.html
  python3 scripts/build_docs_site.py --check
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from validate_skills import parse_frontmatter  # noqa: E402


def read_repo_version() -> str:
    manifest = ROOT / "skill.json"
    if manifest.exists():
        try:
            data = json.loads(manifest.read_text(encoding="utf-8"))
            if isinstance(data, dict) and data.get("version"):
                return str(data["version"])
        except (OSError, json.JSONDecodeError):
            pass
    return "1.1.0"


def collect_catalog() -> dict:
    skills = []
    for sdir in sorted((ROOT / "skills" / "en").iterdir()):
        if not sdir.is_dir() or not (sdir / "SKILL.md").exists():
            continue
        entry: dict = {"name": sdir.name, "langs": {}}
        for lang in ("en", "vi", "zh", "ja"):
            md = ROOT / "skills" / lang / sdir.name / "SKILL.md"
            if md.exists():
                fm, _ = parse_frontmatter(md.read_text(encoding="utf-8"))
                entry["langs"][lang] = str((fm or {}).get("description", ""))
        scripts = sorted(p.name for p in (sdir / "scripts").glob("*.py"))
        entry["validator"] = scripts[0] if scripts else ""
        skills.append(entry)

    techniques = []
    tech_csv = ROOT / "data" / "babok-techniques.csv"
    if tech_csv.exists():
        with tech_csv.open(encoding="utf-8", newline="") as fh:
            for row in csv.DictReader(fh):
                techniques.append(
                    {
                        "id": (row.get("id") or "").strip(),
                        "name": (row.get("technique") or row.get("name") or "").strip(),
                        "purpose": (row.get("purpose") or "").strip(),
                        "tasks": (row.get("babok_tasks") or row.get("mapped_tasks") or "").strip(),
                        "skills": (row.get("mapped_skill") or row.get("mapped_skills") or "").strip(),
                    }
                )

    datasets = []
    total_rows = 0
    for csv_path in sorted((ROOT / "data").glob("*.csv")):
        with csv_path.open(encoding="utf-8", newline="") as fh:
            rows = list(csv.DictReader(fh))
            total_rows += len(rows)
            datasets.append({"file": csv_path.name, "rows": len(rows)})

    return {
        "version": read_repo_version(),
        "skills": skills,
        "techniques": techniques,
        "datasets": datasets,
        "total_rows": total_rows,
        "total_packages": len(skills) * 4,
    }


def render_site(cat: dict) -> str:
    payload = json.dumps(cat, ensure_ascii=False).replace("</", "<\\/")
    version = cat.get("version", "1.1.0")
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>ITBA Agent Skills v{version} — Interactive BABOK v3 Catalog</title>
<style>
:root {{ --bg: #f8fafc; --fg: #0f172a; --card: #ffffff; --border: #cbd5e1; --accent: #0284c7; --muted: #475569; }}
body.dark {{ --bg: #0f172a; --fg: #e2e8f0; --card: #1e293b; --border: #334155; --accent: #38bdf8; --muted: #94a3b8; }}
* {{ box-sizing: border-box; }}
body {{ margin: 0; font-family: system-ui, -apple-system, sans-serif; background: var(--bg); color: var(--fg); }}
header {{ background: linear-gradient(135deg, #0f172a, #0284c7); color: #fff; padding: 36px 24px; }}
.wrap {{ max-width: 1180px; margin: 0 auto; padding: 24px; }}
.stats {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(180px, 1fr)); gap: 12px; margin: 18px 0; }}
.stat {{ background: rgba(255,255,255,0.12); padding: 14px; border-radius: 8px; }}
.controls {{ display: flex; gap: 10px; flex-wrap: wrap; margin-bottom: 18px; }}
input, select, button {{ padding: 9px 12px; border: 1px solid var(--border); border-radius: 6px; background: var(--card); color: var(--fg); font-size: 14px; }}
button {{ cursor: pointer; }}
.grid {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(320px, 1fr)); gap: 14px; }}
.card {{ background: var(--card); border: 1px solid var(--border); border-radius: 10px; padding: 16px; display: flex; flex-direction: column; gap: 8px; }}
.card h3 {{ margin: 0; font-size: 16px; color: var(--accent); }}
.card p {{ margin: 0; font-size: 13px; color: var(--muted); line-height: 1.5; }}
.badge {{ display: inline-block; background: #e0f2fe; color: #0369a1; font-family: monospace; font-size: 11px; padding: 2px 6px; border-radius: 4px; }}
table {{ width: 100%; border-collapse: collapse; background: var(--card); font-size: 13px; margin-top: 12px; }}
th, td {{ border: 1px solid var(--border); padding: 8px; text-align: left; vertical-align: top; }}
pre {{ background: #0f172a; color: #e2e8f0; padding: 14px; border-radius: 8px; overflow-x: auto; font-size: 13px; line-height: 1.55; }}
.sub {{ color: var(--muted); font-size: 13px; margin: 4px 0 0; }}
</style>
</head>
<body>
<header>
  <div class="wrap" style="padding:0">
    <h1 style="margin:0 0 8px">ITBA Agent Skills v{version}</h1>
    <p style="margin:0;opacity:.92">BABOK® Guide v3 + Modern Enterprise ITBA 5-Component Agent Skills Suite (EN / VI / 简体中文 / 日本語)</p>
    <div class="stats">
      <div class="stat"><strong style="font-size:22px">{len(cat['skills'])}</strong><br>Unique Skills</div>
      <div class="stat"><strong style="font-size:22px">{cat['total_packages']}</strong><br>Multilingual Packages</div>
      <div class="stat"><strong style="font-size:22px">{cat['total_rows']}</strong><br>CSV Knowledge Rules ({len(cat['datasets'])} Tables)</div>
      <div class="stat"><strong style="font-size:22px">{len(cat['techniques'])}</strong><br>BABOK v3 Techniques</div>
    </div>
  </div>
</header>
<div class="wrap">
  <div class="controls">
    <input id="q" type="search" placeholder="Search skills or BABOK techniques..." oninput="render()" style="flex:1;min-width:240px" />
    <select id="lang" onchange="render()">
      <option value="en">English (EN)</option>
      <option value="vi">Tiếng Việt (VI)</option>
      <option value="zh">简体中文 (ZH)</option>
      <option value="ja">日本語 (JA)</option>
    </select>
    <button onclick="document.body.classList.toggle('dark')">Toggle Theme</button>
  </div>

  <h2>Interactive Skill Catalog</h2>
  <div id="skills" class="grid"></div>

  <h2 style="margin-top:32px">One-Line Install (`npx` / `curl` / PowerShell), CLI &amp; Local MCP Server</h2>
  <pre># NPX zero-clone one-command install (macOS / Linux / Windows — Node.js 18+)
npx github:Faewon/itba-agent-skills --lang en --target antigravity --global
# (After npm publish: npx itba-agent-skills --lang en --target antigravity --global)

# macOS / Linux zero-clone bootstrapper
curl -fsSL https://raw.githubusercontent.com/Faewon/itba-agent-skills/main/scripts/bootstrap.sh | bash -s -- --lang en --target antigravity --global

# Windows PowerShell zero-clone bootstrapper
&amp; ([scriptblock]::Create((irm https://raw.githubusercontent.com/Faewon/itba-agent-skills/main/scripts/bootstrap.ps1))) -Lang en -Target antigravity -Global

# Unified offline CLI &amp; local MCP server (zero dependencies)
python3 scripts/itba.py doctor
python3 scripts/itba.py score examples/ekyc-onboarding/
python3 mcp/itba_mcp_server.py --self-test</pre>

  <h2 style="margin-top:32px">BABOK® v3 Techniques Explorer ({len(cat['techniques'])})</h2>
  <p class="sub">All 50 BABOK® Guide v3 techniques mapped to BABOK tasks and repository skills.</p>
  <table>
    <thead><tr><th>ID</th><th>Technique</th><th>Purpose</th><th>Mapped Tasks</th><th>Repo Skills</th></tr></thead>
    <tbody id="techs"></tbody>
  </table>
</div>
<script>
const DATA = {payload};
function esc(s) {{ return String(s).replace(/[&<>"]/g, c => ({{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}}[c])); }}
function render() {{
  const q = (document.getElementById('q').value || '').trim().toLowerCase();
  const lang = document.getElementById('lang').value;
  const sWrap = document.getElementById('skills');
  sWrap.innerHTML = DATA.skills
    .filter(s => !q || s.name.toLowerCase().includes(q) || (s.langs[lang] || '').toLowerCase().includes(q))
    .map(s => `<div class="card"><h3>${{esc(s.name)}}</h3><p>${{esc(s.langs[lang] || s.langs.en || '')}}</p><div><span class="badge">${{esc(s.validator)}}</span></div></div>`)
    .join('');
  const tWrap = document.getElementById('techs');
  tWrap.innerHTML = DATA.techniques
    .filter(t => !q || t.name.toLowerCase().includes(q) || t.purpose.toLowerCase().includes(q) || t.skills.toLowerCase().includes(q) || t.id.toLowerCase().includes(q))
    .map(t => `<tr><td><code>${{esc(t.id)}}</code></td><td><strong>${{esc(t.name)}}</strong></td><td>${{esc(t.purpose)}}</td><td>${{esc(t.tasks)}}</td><td><code>${{esc(t.skills)}}</code></td></tr>`)
    .join('');
}}
render();
</script>
</body>
</html>
"""


def main() -> int:
    parser = argparse.ArgumentParser(description="Build or check self-contained static GitHub Pages docs/index.html.")
    parser.add_argument("-o", "--output", default=str(ROOT / "docs" / "index.html"), help="Output HTML path")
    parser.add_argument(
        "--check",
        action="store_true",
        help="Verify that the existing output HTML matches freshly generated output without writing.",
    )
    args = parser.parse_args()

    cat = collect_catalog()
    rendered = render_site(cat)
    out = Path(args.output)

    if args.check:
        if not out.exists():
            print(f"[FAIL] Docs catalog missing: {out}. Run: python3 scripts/build_docs_site.py", file=sys.stderr)
            return 1
        existing = out.read_text(encoding="utf-8")
        if existing != rendered:
            print(
                f"[FAIL] Docs catalog out of date: {out}. Run: python3 scripts/build_docs_site.py",
                file=sys.stderr,
            )
            return 1
        print(f"[PASS] Docs catalog is up to date ({len(cat['skills'])} skills, {cat['total_rows']} rows) -> {out}")
        return 0

    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(rendered, encoding="utf-8")
    print(f"[PASS] Built static docs site ({len(cat['skills'])} skills, {cat['total_packages']} packages) -> {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
