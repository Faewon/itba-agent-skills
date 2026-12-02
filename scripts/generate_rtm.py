#!/usr/bin/env python3
"""
Automatic Bi-Directional Requirements Traceability Matrix (RTM) Generator.

Scans a specification directory of Markdown files, extracts all standard ITBA IDs
(OBJ, BR, FR, NFR, SYS, UC, US, API, TC, TRN, SLIM, ELIM), computes FR-level
bi-directional coverage, flags orphan/untested FRs and TBC markers, and exports
Markdown, RFC-4180 CSV, and/or zero-CDN HTML.

Usage:
  python3 scripts/generate_rtm.py examples/ekyc-onboarding/
  python3 scripts/generate_rtm.py examples/ekyc-onboarding/ --md out/rtm.md --csv out/rtm.csv --html out/rtm.html
"""

from __future__ import annotations

import argparse
import csv
import html
import re
import sys
from pathlib import Path

ID_PATTERNS = {
    "OBJ": re.compile(r"\bOBJ-\d+\b"),
    "BR": re.compile(r"\bBR-\d+\b"),
    "FR": re.compile(r"\bFR-\d+\b"),
    "NFR": re.compile(r"\bNFR-\d+\b"),
    "SYS": re.compile(r"\bSYS-\d+\b"),
    "UC": re.compile(r"\bUC-\d+\b"),
    "US": re.compile(r"\bUS-\d+\b"),
    "API": re.compile(r"\bAPI-\d+\b"),
    "TC": re.compile(r"\bTC-\d+\b"),
    "TRN": re.compile(r"\bTRN-\d+\b"),
    "SLIM": re.compile(r"\bSLIM-\d+\b"),
    "ELIM": re.compile(r"\bELIM-\d+\b"),
}
TBC_RE = re.compile(r"\[(?:TO BE CONFIRMED|CẦN XÁC NHẬN|待确认|要確認)\]", re.IGNORECASE)


def _sort_ids(ids: set[str]) -> list[str]:
    def key(tok: str) -> tuple[str, int]:
        p, n = tok.split("-", 1)
        return (p, int(n))

    return sorted(ids, key=key)


def build_rtm_data(spec_dir: Path) -> dict:
    md_files = sorted(spec_dir.rglob("*.md")) if spec_dir.is_dir() else [spec_dir]
    if not md_files or not any(f.exists() for f in md_files):
        raise ValueError(f"No Markdown files found in {spec_dir}")

    all_ids: dict[str, set[str]] = {k: set() for k in ID_PATTERNS}
    fr_map: dict[str, dict[str, set[str]]] = {}
    tbc_count = 0

    for f in md_files:
        text = f.read_text(encoding="utf-8")
        tbc_count += len(TBC_RE.findall(text))
        for k, pat in ID_PATTERNS.items():
            all_ids[k].update(pat.findall(text))

        # Split by headings or table rows to capture local co-occurrence with FR-xx
        chunks = re.split(r"\n(?=#{1,4}\s)", text)
        for chunk in chunks:
            # Also inspect line-by-line for table rows
            lines = chunk.splitlines()
            table_lines = [ln for ln in lines if ln.strip().startswith("|")]
            units = table_lines + [chunk]
            for unit in units:
                frs = set(ID_PATTERNS["FR"].findall(unit))
                if not frs:
                    continue
                is_table_row = unit.strip().startswith("|")
                for fr in frs:
                    entry = fr_map.setdefault(
                        fr,
                        {
                            "files": set(),
                            "OBJ": set(),
                            "BR": set(),
                            "SYS": set(),
                            "UC_US": set(),
                            "API": set(),
                            "TC": set(),
                        },
                    )
                    entry["files"].add(f.name)
                    if is_table_row or len(frs) <= 2:
                        entry["OBJ"].update(ID_PATTERNS["OBJ"].findall(unit))
                        entry["BR"].update(ID_PATTERNS["BR"].findall(unit))
                        entry["SYS"].update(ID_PATTERNS["SYS"].findall(unit))
                        entry["UC_US"].update(ID_PATTERNS["UC"].findall(unit))
                        entry["UC_US"].update(ID_PATTERNS["US"].findall(unit))
                        entry["API"].update(ID_PATTERNS["API"].findall(unit))
                        entry["TC"].update(ID_PATTERNS["TC"].findall(unit))

    rows = []
    for fr in _sort_ids(all_ids["FR"]):
        entry = fr_map.get(
            fr,
            {"files": set(), "OBJ": set(), "BR": set(), "SYS": set(), "UC_US": set(), "API": set(), "TC": set()},
        )
        has_uc_us = bool(entry["UC_US"])
        has_tc = bool(entry["TC"])
        if has_uc_us and has_tc:
            status = "COVERED"
        elif has_uc_us or has_tc or entry["SYS"]:
            status = "PARTIAL"
        else:
            status = "ORPHAN"
        rows.append(
            {
                "FR": fr,
                "Files": ", ".join(sorted(entry["files"])),
                "OBJ": ", ".join(_sort_ids(entry["OBJ"])),
                "BR": ", ".join(_sort_ids(entry["BR"])),
                "SYS": ", ".join(_sort_ids(entry["SYS"])),
                "UC_US": ", ".join(_sort_ids(entry["UC_US"])),
                "API": ", ".join(_sort_ids(entry["API"])),
                "TC": ", ".join(_sort_ids(entry["TC"])),
                "Status": status,
            }
        )

    total_fr = len(rows)
    uc_cov = sum(1 for r in rows if r["UC_US"])
    tc_cov = sum(1 for r in rows if r["TC"])
    return {
        "spec_dir": str(spec_dir),
        "file_count": len(md_files),
        "counts": {k: len(v) for k, v in all_ids.items()},
        "tbc_count": tbc_count,
        "fr_total": total_fr,
        "fr_uc_pct": round((uc_cov / total_fr) * 100, 1) if total_fr else 0.0,
        "fr_tc_pct": round((tc_cov / total_fr) * 100, 1) if total_fr else 0.0,
        "rows": rows,
    }


def render_markdown(data: dict) -> str:
    lines = [
        f"# Bi-Directional Requirements Traceability Matrix (RTM)",
        "",
        f"- **Source:** `{data['spec_dir']}` ({data['file_count']} Markdown files)",
        f"- **FR -> UC/US Coverage:** `{data['fr_uc_pct']}%` | **FR -> TC Coverage:** `{data['fr_tc_pct']}%` | **Unresolved TBC:** `{data['tbc_count']}`",
        "",
        "| FR ID | Source Files | OBJ | BR | SYS | UC / US | API | TC | Status |",
        "| :-: | :--- | :-: | :-: | :-: | :-: | :-: | :-: | :-: |",
    ]
    for r in data["rows"]:
        lines.append(
            f"| `{r['FR']}` | {r['Files']} | {r['OBJ'] or '—'} | {r['BR'] or '—'} | "
            f"{r['SYS'] or '—'} | {r['UC_US'] or '—'} | {r['API'] or '—'} | {r['TC'] or '—'} | **{r['Status']}** |"
        )
    return "\n".join(lines) + "\n"


def write_csv(data: dict, out_path: Path) -> None:
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with out_path.open("w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["FR ID", "Source Files", "OBJ", "BR", "SYS", "UC/US", "API", "TC", "Status"])
        for r in data["rows"]:
            w.writerow([r["FR"], r["Files"], r["OBJ"], r["BR"], r["SYS"], r["UC_US"], r["API"], r["TC"], r["Status"]])


def render_html(data: dict) -> str:
    trs = []
    for r in data["rows"]:
        badge_cls = "ok" if r["Status"] == "COVERED" else ("warn" if r["Status"] == "PARTIAL" else "err")
        trs.append(
            "<tr>"
            f"<td><code>{html.escape(r['FR'])}</code></td>"
            f"<td>{html.escape(r['Files'])}</td>"
            f"<td>{html.escape(r['OBJ'] or '—')}</td>"
            f"<td>{html.escape(r['BR'] or '—')}</td>"
            f"<td>{html.escape(r['SYS'] or '—')}</td>"
            f"<td>{html.escape(r['UC_US'] or '—')}</td>"
            f"<td>{html.escape(r['API'] or '—')}</td>"
            f"<td>{html.escape(r['TC'] or '—')}</td>"
            f"<td><span class='badge {badge_cls}'>{html.escape(r['Status'])}</span></td>"
            "</tr>"
        )
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>RTM — {html.escape(data['spec_dir'])}</title>
<style>
body {{ font-family: system-ui, -apple-system, sans-serif; margin: 24px; color: #0f172a; background: #f8fafc; }}
h1 {{ margin-top: 0; }}
.kpi {{ display: flex; gap: 16px; margin-bottom: 20px; flex-wrap: wrap; }}
.card {{ background: #fff; border: 1px solid #cbd5e1; border-radius: 8px; padding: 12px 18px; }}
table {{ width: 100%; border-collapse: collapse; background: #fff; font-size: 14px; }}
th, td {{ border: 1px solid #cbd5e1; padding: 8px 10px; text-align: left; }}
th {{ background: #1e293b; color: #fff; }}
.badge {{ padding: 2px 8px; border-radius: 999px; font-weight: 600; font-size: 12px; }}
.ok {{ background: #dcfce7; color: #166534; }}
.warn {{ background: #fef9c3; color: #854d0e; }}
.err {{ background: #fee2e2; color: #991b1b; }}
</style>
</head>
<body>
<h1>Bi-Directional Requirements Traceability Matrix</h1>
<div class="kpi">
  <div class="card"><strong>Files:</strong> {data['file_count']}</div>
  <div class="card"><strong>FR Count:</strong> {data['fr_total']}</div>
  <div class="card"><strong>FR → UC/US:</strong> {data['fr_uc_pct']}%</div>
  <div class="card"><strong>FR → TC:</strong> {data['fr_tc_pct']}%</div>
  <div class="card"><strong>Unresolved TBC:</strong> {data['tbc_count']}</div>
</div>
<table>
<thead><tr><th>FR ID</th><th>Files</th><th>OBJ</th><th>BR</th><th>SYS</th><th>UC/US</th><th>API</th><th>TC</th><th>Status</th></tr></thead>
<tbody>
{''.join(trs)}
</tbody>
</table>
</body>
</html>
"""


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate Bi-Directional RTM in Markdown, CSV, and/or HTML.")
    parser.add_argument("spec_dir", help="Specification directory or Markdown file")
    parser.add_argument("--md", help="Write Markdown RTM output path")
    parser.add_argument("--csv", help="Write RFC-4180 CSV RTM output path")
    parser.add_argument("--html", help="Write standalone offline HTML RTM output path")
    args = parser.parse_args()

    try:
        data = build_rtm_data(Path(args.spec_dir))
    except ValueError as exc:
        print(f"[FAIL] {exc}", file=sys.stderr)
        return 1

    md_out = render_markdown(data)
    wrote_any = False
    if args.md:
        p = Path(args.md)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(md_out, encoding="utf-8")
        print(f"[PASS] Wrote Markdown RTM -> {p}")
        wrote_any = True
    if args.csv:
        p = Path(args.csv)
        write_csv(data, p)
        print(f"[PASS] Wrote CSV RTM -> {p}")
        wrote_any = True
    if args.html:
        p = Path(args.html)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(render_html(data), encoding="utf-8")
        print(f"[PASS] Wrote HTML RTM -> {p}")
        wrote_any = True
    if not wrote_any:
        print(md_out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
