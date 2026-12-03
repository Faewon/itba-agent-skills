#!/usr/bin/env python3
"""
Offline Confluence & Notion Wiki Exporter (Zero External Dependencies).

Converts an ITBA specification directory (.md, .puml, .drawio) into:
  - confluence: Confluence Storage Format XHTML files + _index.xhtml
                (TOC macro, info panel, PlantUML/code macros, clean XHTML tables)
  - notion:     Clean Notion-ready Markdown bundle + README.md index with RTM summary

Usage:
  python3 scripts/export_wiki.py examples/ekyc-onboarding/ --format confluence -o ./out/confluence/
  python3 scripts/export_wiki.py examples/ekyc-onboarding/ --format notion -o ./out/notion/
"""

from __future__ import annotations

import argparse
import html
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from generate_rtm import build_rtm_data  # noqa: E402


def _inline_xhtml(text: str) -> str:
    esc = html.escape(text)
    esc = re.sub(r"`([^`]+)`", r"<code>\1</code>", esc)
    esc = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", esc)
    esc = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", esc)
    return esc


def md_to_confluence_xhtml(md_text: str, title: str) -> str:
    lines = md_text.splitlines()
    out: list[str] = [
        '<ac:structured-macro ac:name="info"><ac:rich-text-body>',
        f"<p><strong>ITBA Artifact:</strong> {html.escape(title)} (exported via ITBA Agent Skills)</p>",
        "</ac:rich-text-body></ac:structured-macro>",
        '<ac:structured-macro ac:name="toc" />',
    ]
    in_code = False
    code_lang = ""
    code_buf: list[str] = []
    in_list = False
    in_table = False

    def close_blocks() -> None:
        nonlocal in_list, in_table
        if in_list:
            out.append("</ul>")
            in_list = False
        if in_table:
            out.append("</tbody></table>")
            in_table = False

    def flush_code() -> None:
        nonlocal in_code, code_lang, code_buf
        body = "\n".join(code_buf).replace("]]>", "]]]]><![CDATA[>")
        lang_param = f'<ac:parameter ac:name="language">{html.escape(code_lang or "text")}</ac:parameter>'
        out.append(
            f'<ac:structured-macro ac:name="code">{lang_param}'
            f"<ac:plain-text-body><![CDATA[{body}]]></ac:plain-text-body></ac:structured-macro>"
        )
        in_code = False
        code_lang = ""
        code_buf = []

    for line in lines:
        s = line.strip()
        if s.startswith("```"):
            close_blocks()
            if not in_code:
                in_code = True
                code_lang = s[3:].strip()
                code_buf = []
            else:
                flush_code()
            continue
        if in_code:
            code_buf.append(line)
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
                header_cells = "".join(f"<th>{_inline_xhtml(c)}</th>" for c in cells)
                out.append(f"<table><thead><tr>{header_cells}</tr></thead><tbody>")
                in_table = True
            else:
                row_cells = "".join(f"<td>{_inline_xhtml(c)}</td>" for c in cells)
                out.append(f"<tr>{row_cells}</tr>")
            continue
        if in_table:
            out.append("</tbody></table>")
            in_table = False
        hm = re.match(r"^(#{1,4})\s+(.+)$", s)
        if hm:
            close_blocks()
            lvl = len(hm.group(1))
            out.append(f"<h{lvl}>{_inline_xhtml(hm.group(2))}</h{lvl}>")
            continue
        if s.startswith(("- ", "* ")):
            if not in_list:
                out.append("<ul>")
                in_list = True
            out.append(f"<li>{_inline_xhtml(s[2:])}</li>")
            continue
        if s.startswith(">"):
            close_blocks()
            out.append(f"<blockquote><p>{_inline_xhtml(s.lstrip('>').strip())}</p></blockquote>")
            continue
        close_blocks()
        out.append(f"<p>{_inline_xhtml(s)}</p>")

    close_blocks()
    if in_code:
        flush_code()
    return "\n".join(out) + "\n"


def code_to_confluence_xhtml(raw: str, title: str, lang: str) -> str:
    safe = raw.replace("]]>", "]]]]><![CDATA[>")
    return (
        f"<h1>{html.escape(title)}</h1>\n"
        f'<ac:structured-macro ac:name="code">'
        f'<ac:parameter ac:name="language">{html.escape(lang)}</ac:parameter>'
        f"<ac:plain-text-body><![CDATA[{safe}]]></ac:plain-text-body>"
        f"</ac:structured-macro>\n"
    )


def export_wiki(spec_dir: Path, fmt: str, out_dir: Path) -> list[Path]:
    if not spec_dir.is_dir():
        raise ValueError(f"Specification directory not found: {spec_dir}")

    files = sorted(
        p for p in spec_dir.rglob("*") if p.is_file() and p.suffix.lower() in (".md", ".puml", ".drawio")
    )
    if not files:
        raise ValueError(f"No .md, .puml, or .drawio files found in {spec_dir}")

    rtm = build_rtm_data(spec_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    written: list[Path] = []

    if fmt == "confluence":
        index_rows: list[str] = []
        for f in files:
            rel = f.relative_to(spec_dir)
            stem_slug = str(rel).replace("/", "__").replace("\\", "__")
            target = out_dir / f"{stem_slug}.xhtml"
            raw = f.read_text(encoding="utf-8")
            if f.suffix.lower() == ".md":
                content = md_to_confluence_xhtml(raw, str(rel))
            elif f.suffix.lower() == ".puml":
                content = code_to_confluence_xhtml(raw, str(rel), "plantuml")
            else:
                content = code_to_confluence_xhtml(raw, str(rel), "xml")
            target.write_text(content, encoding="utf-8")
            written.append(target)
            index_rows.append(f"<tr><td>{html.escape(str(rel))}</td><td><code>{html.escape(target.name)}</code></td></tr>")

        index_html = "\n".join(
            [
                f"<h1>{html.escape(spec_dir.name)} — ITBA Specification Space</h1>",
                '<ac:structured-macro ac:name="info"><ac:rich-text-body>',
                f"<p><strong>Artifacts:</strong> {len(files)} | "
                f"<strong>FR → UC/US:</strong> {rtm['fr_uc_pct']}% | "
                f"<strong>FR → TC:</strong> {rtm['fr_tc_pct']}% | "
                f"<strong>Unresolved TBC:</strong> {rtm['tbc_count']}</p>",
                "</ac:rich-text-body></ac:structured-macro>",
                "<table><thead><tr><th>Source Artifact</th><th>Confluence Storage File</th></tr></thead><tbody>",
                *index_rows,
                "</tbody></table>",
            ]
        ) + "\n"
        idx_path = out_dir / "_index.xhtml"
        idx_path.write_text(index_html, encoding="utf-8")
        written.append(idx_path)
        return written

    # Notion Markdown bundle
    index_lines = [
        f"# {spec_dir.name} — ITBA Specification Hub (Notion Ready)",
        "",
        f"> **Artifacts:** {len(files)} | **FR → UC/US:** {rtm['fr_uc_pct']}% | "
        f"**FR → TC:** {rtm['fr_tc_pct']}% | **Unresolved TBC:** {rtm['tbc_count']}",
        "",
        "## Specification Index",
        "",
        "| Artifact | Type | Notion Page |",
        "|---|---|---|",
    ]
    for f in files:
        rel = f.relative_to(spec_dir)
        raw = f.read_text(encoding="utf-8")
        if f.suffix.lower() == ".md":
            out_name = f"{rel.stem}.md"
            target = out_dir / out_name
            target.write_text(raw, encoding="utf-8")
            kind = "Markdown Spec"
        elif f.suffix.lower() == ".puml":
            out_name = f"{rel.stem}-diagram.md"
            target = out_dir / out_name
            target.write_text(f"# {rel.name}\n\n```plantuml\n{raw.rstrip()}\n```\n", encoding="utf-8")
            kind = "PlantUML Diagram"
        else:
            out_name = f"{rel.stem}-diagram.md"
            target = out_dir / out_name
            target.write_text(f"# {rel.name}\n\n```xml\n{raw.rstrip()}\n```\n", encoding="utf-8")
            kind = "Draw.io XML"
        written.append(target)
        index_lines.append(f"| `{rel}` | {kind} | [{out_name}](./{out_name}) |")

    if rtm["rows"]:
        index_lines.extend(
            [
                "",
                "## Requirements Traceability Summary",
                "",
                "| FR | BR | UC/US | TC | Status |",
                "|---|---|---|---|---|",
            ]
        )
        for row in rtm["rows"]:
            index_lines.append(
                f"| `{row['FR']}` | {row['BR'] or '—'} | {row['UC_US'] or '—'} | {row['TC'] or '—'} | {row['Status']} |"
            )

    readme_path = out_dir / "README.md"
    readme_path.write_text("\n".join(index_lines) + "\n", encoding="utf-8")
    written.append(readme_path)
    return written


def main() -> int:
    parser = argparse.ArgumentParser(description="Export ITBA specs to Confluence Storage XHTML or Notion Markdown.")
    parser.add_argument("spec_dir", help="Path to specification directory")
    parser.add_argument(
        "--format",
        choices=("confluence", "notion"),
        default="confluence",
        help="Target wiki format: confluence | notion",
    )
    parser.add_argument("-o", "--output", required=True, help="Output directory path")
    args = parser.parse_args()

    try:
        written = export_wiki(Path(args.spec_dir), args.format, Path(args.output))
    except ValueError as exc:
        print(f"[FAIL] {exc}", file=sys.stderr)
        return 1

    print(f"[PASS] Exported {len(written)} {args.format.upper()} wiki page(s) -> {args.output}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
