#!/usr/bin/env python3
"""
Single-File Offline Interactive Specification Portal Exporter (Zero External CDN).

Compiles all Markdown (.md), PlantUML (.puml), and Draw.io (.drawio) artifacts
in a specification directory into ONE self-contained HTML portal with:
  - Sidebar document navigation + instant live search filter
  - Light / Dark mode toggle
  - Clickable requirement ID pills (FR-xx, BR-xx, UC-xx, US-xx, TC-xx, API-xx, SYS-xx, OBJ-xx)
  - Auto-generated Bi-Directional RTM Dashboard tab
  - Per-artifact Quality Gate validation badges (Pass / Fail / Info)
  - Optional offline Change Impact Diff tab (--diff-base <baseline_dir>)

Usage:
  python3 scripts/export_html_portal.py examples/ekyc-onboarding/ -o ./out/ekyc-portal.html --title "eKYC Spec Portal"
  python3 scripts/export_html_portal.py examples/ekyc-onboarding/ --diff-base ./prev-spec/ -o ./out/diff-portal.html
"""

from __future__ import annotations

import argparse
import html
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
from generate_rtm import build_rtm_data  # noqa: E402

ID_PILL_RE = re.compile(r"\b((?:OBJ|BR|FR|NFR|SYS|UC|US|API|TC|TRN|SLIM|ELIM|DE|AI|PII|ORR|EVT|CR)-\d+)\b")

FILENAME_SKILL_HINTS: list[tuple[str, str, tuple[str, ...]]] = [
    ("solution-eval", "ba-solution-evaluation", (".md",)),
    ("business-case", "ba-business-case-value", (".md",)),
    ("strategy", "ba-strategy-analysis", (".md",)),
    ("brd", "ba-brd-writer", (".md",)),
    ("srs", "ba-srs-writer", (".md",)),
    ("use-case", "ba-usecase-spec", (".md",)),
    ("use_case", "ba-usecase-spec", (".md",)),
    ("usecase", "ba-usecase-spec", (".md",)),
    ("user-stor", "ba-user-story", (".md",)),
    ("uat-", "ba-uat-test-suite", (".md",)),
    ("uat_", "ba-uat-test-suite", (".md",)),
    ("test-case", "ba-uat-test-suite", (".md",)),
    ("sequence", "ba-api-integration-spec", (".puml",)),
    ("erd", "ba-erd-data-model", (".puml",)),
    ("lifecycle", "ba-uml-state-activity", (".puml",)),
    ("state", "ba-uml-state-activity", (".puml",)),
    ("risk", "ba-risk-analysis", (".md",)),
    ("ba-plan", "ba-planning-governance", (".md",)),
    ("decision", "ba-decision-rules-model", (".md",)),
    ("stakeholder", "ba-stakeholder-scope", (".md",)),
    ("rbac", "ba-rbac-audit-spec", (".md",)),
    ("migration", "ba-data-migration-cutover", (".md",)),
    ("ai-agent", "ba-ai-agent-requirements", (".md",)),
    ("privacy", "ba-compliance-privacy-spec", (".md",)),
    ("compliance", "ba-compliance-privacy-spec", (".md",)),
    ("event", "ba-event-architecture-spec", (".md",)),
    ("release", "ba-release-readiness-training", (".md",)),
    ("orr", "ba-release-readiness-training", (".md",)),
]


def infer_validator_for(file_path: Path) -> tuple[str, Path] | None:
    stem = file_path.stem.lower()
    ext = file_path.suffix.lower()
    if ext == ".drawio":
        v = ROOT / "skills" / "en" / "ba-bpmn-architect" / "scripts" / "validate_drawio_xml.py"
        return ("ba-bpmn-architect", v) if v.exists() else None
    for hint, skill_name, allowed_exts in FILENAME_SKILL_HINTS:
        if ext in allowed_exts and hint in stem:
            sdir = ROOT / "skills" / "en" / skill_name / "scripts"
            if sdir.is_dir():
                scripts = sorted(sdir.glob("*.py"))
                if scripts:
                    return (skill_name, scripts[0])
    return None


def check_artifact_quality(file_path: Path) -> dict[str, str]:
    match = infer_validator_for(file_path)
    if not match:
        return {"status": "INFO", "skill": "", "detail": "No matched validator"}
    skill_name, script_path = match
    proc = subprocess.run(
        [sys.executable, str(script_path), str(file_path)],
        capture_output=True,
        text=True,
        cwd=str(ROOT),
    )
    summary = (proc.stdout.strip() or proc.stderr.strip() or "").splitlines()
    detail = summary[-1] if summary else ("PASS" if proc.returncode == 0 else "FAIL")
    return {
        "status": "PASS" if proc.returncode == 0 else "FAIL",
        "skill": skill_name,
        "detail": detail[:220],
    }


def extract_id_contexts(spec_dir: Path) -> dict[str, str]:
    contexts: dict[str, str] = {}
    for p in sorted(spec_dir.rglob("*.md")):
        for line in p.read_text(encoding="utf-8").splitlines():
            for match in ID_PILL_RE.findall(line):
                contexts.setdefault(match, f"{p.name}: {line.strip()[:160]}")
    return contexts


def compute_diff_data(base_dir: Path, current_dir: Path) -> dict[str, list[dict[str, str]]]:
    base_map = extract_id_contexts(base_dir)
    curr_map = extract_id_contexts(current_dir)
    added = [{"id": k, "context": curr_map[k]} for k in sorted(curr_map.keys() - base_map.keys())]
    removed = [{"id": k, "context": base_map[k]} for k in sorted(base_map.keys() - curr_map.keys())]
    modified = [
        {"id": k, "before": base_map[k], "after": curr_map[k]}
        for k in sorted(base_map.keys() & curr_map.keys())
        if base_map[k] != curr_map[k]
    ]
    return {"added": added, "removed": removed, "modified": modified}


def md_to_html(md_text: str) -> str:
    lines = md_text.splitlines()
    out: list[str] = []
    in_code = False
    in_list = False
    in_table = False

    def format_inline(s: str) -> str:
        esc = html.escape(s)
        esc = re.sub(r"`([^`]+)`", r"<code>\1</code>", esc)
        esc = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", esc)
        esc = ID_PILL_RE.sub(r'<button class="id-pill" onclick="filterById(\'\1\')">\1</button>', esc)
        return esc

    def close_blocks() -> None:
        nonlocal in_list, in_table
        if in_list:
            out.append("</ul>")
            in_list = False
        if in_table:
            out.append("</tbody></table>")
            in_table = False

    for line in lines:
        s = line.strip()
        if s.startswith("```"):
            close_blocks()
            if not in_code:
                out.append("<pre><code>")
                in_code = True
            else:
                out.append("</code></pre>")
                in_code = False
            continue
        if in_code:
            out.append(html.escape(line))
            continue
        if not s:
            close_blocks()
            continue
        if s.startswith("|") and s.endswith("|"):
            cells = [c.strip() for c in s.strip("|").split("|")]
            if all(set(c) <= {"-", ":", " "} for c in cells):
                continue
            if not in_table:
                if in_list:
                    out.append("</ul>")
                    in_list = False
                out.append("<table><thead><tr>" + "".join(f"<th>{format_inline(c)}</th>" for c in cells) + "</tr></thead><tbody>")
                in_table = True
            else:
                out.append("<tr>" + "".join(f"<td>{format_inline(c)}</td>" for c in cells) + "</tr>")
            continue
        if in_table:
            out.append("</tbody></table>")
            in_table = False
        hm = re.match(r"^(#{1,4})\s+(.+)$", s)
        if hm:
            close_blocks()
            lvl = len(hm.group(1))
            out.append(f"<h{lvl}>{format_inline(hm.group(2))}</h{lvl}>")
            continue
        if s.startswith(("- ", "* ")):
            if not in_list:
                out.append("<ul>")
                in_list = True
            out.append(f"<li>{format_inline(s[2:])}</li>")
            continue
        close_blocks()
        out.append(f"<p>{format_inline(s)}</p>")

    close_blocks()
    if in_code:
        out.append("</code></pre>")
    return "\n".join(out)


def build_portal(
    spec_dir: Path,
    title: str,
    diff_base: Path | None = None,
    check_quality: bool = True,
) -> str:
    if not spec_dir.is_dir():
        raise ValueError(f"Specification directory not found: {spec_dir}")

    files = sorted(
        p for p in spec_dir.rglob("*") if p.is_file() and p.suffix.lower() in (".md", ".puml", ".drawio")
    )
    if not files:
        raise ValueError(f"No .md, .puml, or .drawio files found in {spec_dir}")

    rtm = build_rtm_data(spec_dir)
    docs_payload = []
    pass_count = 0
    fail_count = 0

    for idx, f in enumerate(files):
        raw = f.read_text(encoding="utf-8")
        qinfo = check_artifact_quality(f) if check_quality else {"status": "INFO", "skill": "", "detail": "Skipped"}
        if qinfo["status"] == "PASS":
            pass_count += 1
        elif qinfo["status"] == "FAIL":
            fail_count += 1

        badge_banner = ""
        if qinfo["skill"]:
            cls = "badge-pass" if qinfo["status"] == "PASS" else "badge-fail"
            badge_banner = (
                f'<div class="q-banner"><span class="q-badge {cls}">{html.escape(qinfo["status"])}</span> '
                f'<code>{html.escape(qinfo["skill"])}</code> — {html.escape(qinfo["detail"])}</div>'
            )

        if f.suffix.lower() == ".md":
            rendered = badge_banner + md_to_html(raw)
        else:
            rendered = badge_banner + f"<h2>{html.escape(f.name)}</h2><pre><code>{html.escape(raw)}</code></pre>"

        docs_payload.append(
            {
                "id": f"doc-{idx}",
                "name": str(f.relative_to(spec_dir)),
                "ext": f.suffix.lower(),
                "status": qinfo["status"],
                "html": rendered,
                "plain": raw.lower(),
            }
        )

    if diff_base is not None:
        if not diff_base.is_dir():
            raise ValueError(f"Diff baseline directory not found: {diff_base}")
        diff = compute_diff_data(diff_base, spec_dir)
        added_rows = "".join(
            f"<tr><td><span class='q-badge badge-pass'>ADDED</span></td><td><code>{html.escape(i['id'])}</code></td><td>{html.escape(i['context'])}</td></tr>"
            for i in diff["added"]
        )
        removed_rows = "".join(
            f"<tr><td><span class='q-badge badge-fail'>REMOVED</span></td><td><code>{html.escape(i['id'])}</code></td><td>{html.escape(i['context'])}</td></tr>"
            for i in diff["removed"]
        )
        mod_rows = "".join(
            f"<tr><td><span class='q-badge badge-info'>CHANGED</span></td><td><code>{html.escape(i['id'])}</code></td><td><strong>Before:</strong> {html.escape(i['before'])}<br><strong>After:</strong> {html.escape(i['after'])}</td></tr>"
            for i in diff["modified"]
        )
        diff_html = (
            f"<h1>Change Impact Diff</h1>"
            f"<p><strong>Baseline:</strong> <code>{html.escape(str(diff_base))}</code> → "
            f"<strong>Target:</strong> <code>{html.escape(str(spec_dir))}</code></p>"
            f"<p><strong>Added IDs:</strong> {len(diff['added'])} | "
            f"<strong>Modified IDs:</strong> {len(diff['modified'])} | "
            f"<strong>Removed IDs:</strong> {len(diff['removed'])}</p>"
            f"<table><thead><tr><th>Change</th><th>ID</th><th>Details</th></tr></thead>"
            f"<tbody>{added_rows}{mod_rows}{removed_rows or ''}</tbody></table>"
        )
        docs_payload.insert(
            0,
            {
                "id": "doc-diff",
                "name": "Change Impact Diff",
                "ext": ".diff",
                "status": "INFO",
                "html": diff_html,
                "plain": "change impact diff added removed modified "
                + " ".join(i["id"].lower() for i in diff["added"] + diff["removed"] + diff["modified"]),
            },
        )

    rtm_rows_html = "".join(
        "<tr>"
        f"<td><button class='id-pill' onclick=\"filterById('{html.escape(r['FR'])}')\">{html.escape(r['FR'])}</button></td>"
        f"<td>{html.escape(r['Files'])}</td>"
        f"<td>{html.escape(r['BR'] or '—')}</td>"
        f"<td>{html.escape(r['UC_US'] or '—')}</td>"
        f"<td>{html.escape(r['TC'] or '—')}</td>"
        f"<td><strong>{html.escape(r['Status'])}</strong></td>"
        "</tr>"
        for r in rtm["rows"]
    )
    rtm_html = (
        f"<h1>RTM &amp; Quality Dashboard</h1>"
        f"<p><strong>Files:</strong> {rtm['file_count']} | "
        f"<strong>Validators:</strong> {pass_count} PASS / {fail_count} FAIL | "
        f"<strong>FR → UC/US:</strong> {rtm['fr_uc_pct']}% | "
        f"<strong>FR → TC:</strong> {rtm['fr_tc_pct']}% | "
        f"<strong>Unresolved TBC:</strong> {rtm['tbc_count']}</p>"
        f"<table><thead><tr><th>FR</th><th>Files</th><th>BR</th><th>UC/US</th><th>TC</th><th>Status</th></tr></thead>"
        f"<tbody>{rtm_rows_html}</tbody></table>"
    )
    docs_payload.insert(
        0,
        {
            "id": "doc-rtm",
            "name": "RTM Dashboard",
            "ext": ".rtm",
            "status": "PASS" if fail_count == 0 else "FAIL",
            "html": rtm_html,
            "plain": "rtm traceability dashboard " + " ".join(r["FR"].lower() for r in rtm["rows"]),
        },
    )

    payload_json = json.dumps(docs_payload, ensure_ascii=False).replace("</", "<\\/")
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title>
<style>
:root {{ --bg: #f8fafc; --fg: #0f172a; --panel: #ffffff; --border: #cbd5e1; --accent: #0284c7; --pill: #e0f2fe; }}
body.dark {{ --bg: #0f172a; --fg: #e2e8f0; --panel: #1e293b; --border: #334155; --accent: #38bdf8; --pill: #0c4a6e; }}
* {{ box-sizing: border-box; }}
body {{ margin: 0; font-family: system-ui, -apple-system, sans-serif; background: var(--bg); color: var(--fg); display: flex; min-height: 100vh; }}
aside {{ width: 310px; border-right: 1px solid var(--border); background: var(--panel); padding: 16px; display: flex; flex-direction: column; gap: 10px; }}
main {{ flex: 1; padding: 28px 36px; overflow-y: auto; max-width: 1120px; }}
input {{ width: 100%; padding: 8px 10px; border: 1px solid var(--border); border-radius: 6px; background: var(--bg); color: var(--fg); }}
.nav-btn {{ width: 100%; display: flex; justify-content: space-between; align-items: center; gap: 6px; text-align: left; padding: 8px 10px; border: 1px solid transparent; border-radius: 6px; background: transparent; color: var(--fg); cursor: pointer; font-size: 13px; }}
.nav-btn.active, .nav-btn:hover {{ background: var(--pill); border-color: var(--accent); }}
.id-pill {{ background: var(--pill); color: var(--accent); border: 1px solid var(--accent); border-radius: 4px; padding: 1px 6px; font-family: monospace; font-size: 12px; cursor: pointer; }}
.q-badge {{ display: inline-block; font-size: 10px; font-weight: 700; padding: 2px 6px; border-radius: 999px; font-family: monospace; }}
.badge-pass {{ background: #dcfce7; color: #166534; }}
.badge-fail {{ background: #fee2e2; color: #991b1b; }}
.badge-info {{ background: #e2e8f0; color: #334155; }}
.q-banner {{ background: var(--panel); border: 1px solid var(--border); border-radius: 8px; padding: 10px 12px; margin-bottom: 16px; font-size: 13px; }}
table {{ width: 100%; border-collapse: collapse; margin: 14px 0; font-size: 14px; }}
th, td {{ border: 1px solid var(--border); padding: 8px; text-align: left; }}
pre {{ background: #0f172a; color: #e2e8f0; padding: 12px; border-radius: 6px; overflow-x: auto; }}
.topbar {{ display: flex; justify-content: space-between; align-items: center; }}
</style>
</head>
<body>
<aside>
  <div class="topbar">
    <strong>{html.escape(title)}</strong>
    <button onclick="document.body.classList.toggle('dark')">Theme</button>
  </div>
  <input id="search" type="search" placeholder="Search ID or keyword (e.g. FR-01)..." oninput="renderNav()" />
  <div id="nav"></div>
</aside>
<main id="content"></main>
<script>
const DOCS = {payload_json};
let activeId = DOCS[0].id;
function filterById(id) {{
  document.getElementById('search').value = id;
  renderNav();
}}
function selectDoc(id) {{
  activeId = id;
  const doc = DOCS.find(d => d.id === id) || DOCS[0];
  document.getElementById('content').innerHTML = doc.html;
  renderNav();
}}
function badgeClass(status) {{
  if (status === 'PASS') return 'badge-pass';
  if (status === 'FAIL') return 'badge-fail';
  return 'badge-info';
}}
function renderNav() {{
  const q = (document.getElementById('search').value || '').trim().toLowerCase();
  const nav = document.getElementById('nav');
  nav.innerHTML = '';
  const filtered = DOCS.filter(d => !q || d.name.toLowerCase().includes(q) || d.plain.includes(q));
  filtered.forEach(d => {{
    const btn = document.createElement('button');
    btn.className = 'nav-btn' + (d.id === activeId ? ' active' : '');
    const label = document.createElement('span');
    label.textContent = d.name;
    btn.appendChild(label);
    if (d.status) {{
      const badge = document.createElement('span');
      badge.className = 'q-badge ' + badgeClass(d.status);
      badge.textContent = d.status;
      btn.appendChild(badge);
    }}
    btn.onclick = () => selectDoc(d.id);
    nav.appendChild(btn);
  }});
}}
selectDoc(activeId);
</script>
</body>
</html>
"""


def main() -> int:
    parser = argparse.ArgumentParser(description="Export a specification directory into a single offline HTML portal.")
    parser.add_argument("spec_dir", help="Path to specification directory")
    parser.add_argument("-o", "--output", required=True, help="Output HTML file path")
    parser.add_argument("--title", default="ITBA Specification Portal", help="Portal title")
    parser.add_argument("--diff-base", default="", help="Optional baseline spec directory to generate Change Impact Diff tab")
    parser.add_argument("--no-quality-check", action="store_true", help="Skip running per-artifact skill validators")
    args = parser.parse_args()

    diff_base = Path(args.diff_base) if args.diff_base else None
    try:
        html_doc = build_portal(
            Path(args.spec_dir),
            args.title,
            diff_base=diff_base,
            check_quality=not args.no_quality_check,
        )
    except ValueError as exc:
        print(f"[FAIL] {exc}", file=sys.stderr)
        return 1

    out = Path(args.output)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html_doc, encoding="utf-8")
    print(f"[PASS] Exported offline interactive HTML portal -> {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
