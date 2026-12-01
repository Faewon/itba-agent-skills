#!/usr/bin/env python3
"""
Zero-Dependency ITBA Office Exporter (Markdown -> Word .docx & Multi-Sheet Excel .xlsx).

Converts ITBA Markdown specifications (BRD, SRS, Stakeholder Register, Field Mapping,
UAT Test Cases, RTM) into valid OpenXML .docx and .xlsx documents using only the
Python 3 standard library (zipfile + OOXML).

Usage:
  python3 scripts/export_office.py --docx examples/ekyc-onboarding/brd.md -o out/brd.docx
  python3 scripts/export_office.py --xlsx examples/ekyc-onboarding/ -o out/ekyc-tables.xlsx
"""

from __future__ import annotations

import argparse
import datetime as dt
import re
import sys
import zipfile
from pathlib import Path
from xml.sax.saxutils import escape

TABLE_SEP_RE = re.compile(r"^\s*\|?(?:\s*:?-+:?\s*\|)+\s*:?-+:?\s*\|?\s*$")
INLINE_CODE_RE = re.compile(r"`([^`]+)`")
BOLD_RE = re.compile(r"\*\*([^*]+)\*\*")
LINK_RE = re.compile(r"\[([^\]]+)\]\([^)]+\)")


def clean_md_text(text: str) -> str:
    text = LINK_RE.sub(r"\1", text)
    text = BOLD_RE.sub(r"\1", text)
    text = INLINE_CODE_RE.sub(r"\1", text)
    return text.strip()


def split_pipe_row(line: str) -> list[str]:
    stripped = line.strip()
    if stripped.startswith("|"):
        stripped = stripped[1:]
    if stripped.endswith("|"):
        stripped = stripped[:-1]
    return [clean_md_text(c) for c in stripped.split("|")]


def parse_markdown_blocks(md_text: str) -> list[dict]:
    """Parse Markdown into structured blocks: heading, paragraph, bullet, code, table."""
    lines = md_text.splitlines()
    blocks: list[dict] = []
    i = 0
    n = len(lines)

    while i < n:
        raw = lines[i]
        stripped = raw.strip()

        if not stripped or stripped == "---":
            i += 1
            continue

        # Fenced code block
        if stripped.startswith("```"):
            code_lines: list[str] = []
            i += 1
            while i < n and not lines[i].strip().startswith("```"):
                code_lines.append(lines[i])
                i += 1
            i += 1
            blocks.append({"type": "code", "text": "\n".join(code_lines)})
            continue

        # Headings
        m_h = re.match(r"^(#{1,4})\s+(.*)$", stripped)
        if m_h:
            blocks.append(
                {"type": "heading", "level": len(m_h.group(1)), "text": clean_md_text(m_h.group(2))}
            )
            i += 1
            continue

        # Pipe table
        if "|" in stripped and i + 1 < n and TABLE_SEP_RE.match(lines[i + 1]):
            headers = split_pipe_row(stripped)
            rows: list[list[str]] = []
            i += 2
            while i < n and "|" in lines[i] and lines[i].strip():
                if TABLE_SEP_RE.match(lines[i]):
                    i += 1
                    continue
                row = split_pipe_row(lines[i])
                if len(row) < len(headers):
                    row.extend([""] * (len(headers) - len(row)))
                rows.append(row[: len(headers)])
                i += 1
            blocks.append({"type": "table", "headers": headers, "rows": rows})
            continue

        # Bullet / numbered list
        m_li = re.match(r"^(?:[-*]|\d+\.)\s+(.*)$", stripped)
        if m_li:
            blocks.append({"type": "bullet", "text": clean_md_text(m_li.group(1))})
            i += 1
            continue

        # Regular paragraph
        para_lines = [stripped]
        i += 1
        while (
            i < n
            and lines[i].strip()
            and not lines[i].strip().startswith(("#", "```", "---", "- ", "* "))
            and not re.match(r"^\d+\.\s+", lines[i].strip())
            and not ("|" in lines[i] and i + 1 < n and TABLE_SEP_RE.match(lines[i + 1]))
        ):
            para_lines.append(lines[i].strip())
            i += 1
        blocks.append({"type": "paragraph", "text": clean_md_text(" ".join(para_lines))})

    return blocks


def _docx_paragraph(text: str, *, bold: bool = False, size_half_pt: int = 21, color: str = "1E293B", space_before: int = 80, space_after: int = 80, left_indent: int = 0) -> str:
    ind_xml = f'<w:ind w:left="{left_indent}"/>' if left_indent else ""
    b_xml = "<w:b/>" if bold else ""
    return (
        "<w:p>"
        f'<w:pPr><w:spacing w:before="{space_before}" w:after="{space_after}"/>{ind_xml}</w:pPr>'
        f'<w:r><w:rPr><w:rFonts w:ascii="Calibri" w:hAnsi="Calibri"/>{b_xml}'
        f'<w:color w:val="{color}"/><w:sz w:val="{size_half_pt}"/></w:rPr>'
        f'<w:t xml:space="preserve">{escape(text)}</w:t></w:r>'
        "</w:p>"
    )


def _docx_table(headers: list[str], rows: list[list[str]]) -> str:
    borders = (
        '<w:tblBorders>'
        '<w:top w:val="single" w:sz="4" w:space="0" w:color="CBD5E1"/>'
        '<w:left w:val="single" w:sz="4" w:space="0" w:color="CBD5E1"/>'
        '<w:bottom w:val="single" w:sz="4" w:space="0" w:color="CBD5E1"/>'
        '<w:right w:val="single" w:sz="4" w:space="0" w:color="CBD5E1"/>'
        '<w:insideH w:val="single" w:sz="4" w:space="0" w:color="E2E8F0"/>'
        '<w:insideV w:val="single" w:sz="4" w:space="0" w:color="E2E8F0"/>'
        "</w:tblBorders>"
    )
    tbl_pr = f'<w:tblPr><w:tblW w:w="9360" w:type="dxa"/>{borders}</w:tblPr>'

    def make_row(cells: list[str], is_header: bool) -> str:
        tcs = []
        shd = '<w:shd w:val="clear" w:color="auto" w:fill="0F172A"/>' if is_header else ""
        color = "FFFFFF" if is_header else "1E293B"
        for val in cells:
            p = _docx_paragraph(val, bold=is_header, size_half_pt=19, color=color, space_before=40, space_after=40)
            tcs.append(f"<w:tc><w:tcPr>{shd}</w:tcPr>{p}</w:tc>")
        return "<w:tr>" + "".join(tcs) + "</w:tr>"

    row_xml = [make_row(headers, True)] + [make_row(r, False) for r in rows]
    return f"<w:tbl>{tbl_pr}{''.join(row_xml)}</w:tbl>"


def export_markdown_to_docx(md_files: list[Path], out_path: Path) -> int:
    body_parts: list[str] = []
    block_count = 0

    for idx, md_file in enumerate(md_files):
        if idx > 0:
            body_parts.append('<w:p><w:r><w:br w:type="page"/></w:r></w:p>')
        blocks = parse_markdown_blocks(md_file.read_text(encoding="utf-8"))
        block_count += len(blocks)
        for blk in blocks:
            btype = blk["type"]
            if btype == "heading":
                lvl = blk["level"]
                sz = {1: 34, 2: 26, 3: 23}.get(lvl, 21)
                col = "0F172A" if lvl <= 2 else "059669"
                body_parts.append(
                    _docx_paragraph(blk["text"], bold=True, size_half_pt=sz, color=col, space_before=180, space_after=80)
                )
            elif btype == "bullet":
                body_parts.append(_docx_paragraph(f"•  {blk['text']}", left_indent=360, space_before=40, space_after=40))
            elif btype == "code":
                for cln in blk["text"].splitlines():
                    body_parts.append(
                        _docx_paragraph(cln, size_half_pt=18, color="334155", space_before=20, space_after=20, left_indent=240)
                    )
            elif btype == "table":
                body_parts.append(_docx_table(blk["headers"], blk["rows"]))
                body_parts.append(_docx_paragraph("", space_before=40, space_after=40))
            else:
                body_parts.append(_docx_paragraph(blk["text"]))

    document_xml = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
        "<w:body>"
        + "".join(body_parts)
        + '<w:sectPr><w:pgSz w:w="12240" w:h="15840"/>'
        '<w:pgMar w:top="1080" w:right="1080" w:bottom="1080" w:left="1080"/></w:sectPr>'
        "</w:body></w:document>"
    )

    content_types = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
        '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
        '<Default Extension="xml" ContentType="application/xml"/>'
        '<Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>'
        '<Override PartName="/docProps/core.xml" ContentType="application/vnd.openxmlformats-package.core-properties+xml"/>'
        "</Types>"
    )
    rels = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
        '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>'
        '<Relationship Id="rId2" Type="http://schemas.openxmlformats.org/package/2006/relationships/metadata/core-properties" Target="docProps/core.xml"/>'
        "</Relationships>"
    )
    now_iso = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    core_xml = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties" '
        'xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:dcterms="http://purl.org/dc/terms/" '
        'xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">'
        "<dc:title>ITBA Specification Export</dc:title>"
        "<dc:creator>ITBA Agent Skills v1.0</dc:creator>"
        f'<dcterms:created xsi:type="dcterms:W3CDTF">{now_iso}</dcterms:created>'
        "</cp:coreProperties>"
    )

    out_path.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(out_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        zf.writestr("[Content_Types].xml", content_types)
        zf.writestr("_rels/.rels", rels)
        zf.writestr("word/document.xml", document_xml)
        zf.writestr("docProps/core.xml", core_xml)

    return block_count


def _excel_col_letter(idx: int) -> str:
    res = ""
    while idx > 0:
        idx, rem = divmod(idx - 1, 26)
        res = chr(65 + rem) + res
    return res


def _sanitize_sheet_name(raw: str, used: set[str]) -> str:
    cleaned = re.sub(r"[:\\/?*\[\]]", " ", raw).strip() or "Sheet"
    base = cleaned[:28].strip()
    cand = base
    suffix = 2
    while cand.lower() in used:
        cand = f"{base[:25]}_{suffix}"
        suffix += 1
    used.add(cand.lower())
    return cand


def export_tables_to_xlsx(md_files: list[Path], out_path: Path) -> int:
    sheets: list[tuple[str, list[str], list[list[str]]]] = []
    used_names: set[str] = set()

    for md_file in md_files:
        blocks = parse_markdown_blocks(md_file.read_text(encoding="utf-8"))
        current_heading = md_file.stem
        for blk in blocks:
            if blk["type"] == "heading":
                current_heading = f"{md_file.stem} - {blk['text']}"
            elif blk["type"] == "table":
                sname = _sanitize_sheet_name(current_heading, used_names)
                sheets.append((sname, blk["headers"], blk["rows"]))

    if not sheets:
        sheets.append(("Summary", ["Source File", "Note"], [[f.name, "No Markdown tables found"] for f in md_files]))

    styles_xml = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<styleSheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">'
        '<fonts count="2">'
        '<font><sz val="11"/><color rgb="FF1E293B"/><name val="Calibri"/></font>'
        '<font><b/><sz val="11"/><color rgb="FFFFFFFF"/><name val="Calibri"/></font>'
        "</fonts>"
        '<fills count="3">'
        '<fill><patternFill patternType="none"/></fill>'
        '<fill><patternFill patternType="gray125"/></fill>'
        '<fill><patternFill patternType="solid"><fgColor rgb="FF0F172A"/></patternFill></fill>'
        "</fills>"
        '<borders count="2">'
        "<border><left/><right/><top/><bottom/><diagonal/></border>"
        '<border><left style="thin"><color rgb="FFCBD5E1"/></left><right style="thin"><color rgb="FFCBD5E1"/></right>'
        '<top style="thin"><color rgb="FFCBD5E1"/></top><bottom style="thin"><color rgb="FFCBD5E1"/></bottom><diagonal/></border>'
        "</borders>"
        '<cellStyleXfs count="1"><xf numFmtId="0" fontId="0" fillId="0" borderId="0"/></cellStyleXfs>'
        '<cellXfs count="2">'
        '<xf numFmtId="0" fontId="0" fillId="0" borderId="1" xfId="0" applyBorder="1" applyAlignment="1"><alignment wrapText="1" vertical="top"/></xf>'
        '<xf numFmtId="0" fontId="1" fillId="2" borderId="1" xfId="0" applyFont="1" applyFill="1" applyBorder="1" applyAlignment="1"><alignment wrapText="1" vertical="center"/></xf>'
        "</cellXfs></styleSheet>"
    )

    wb_sheets_xml: list[str] = []
    wb_rels_xml: list[str] = [
        '<Relationship Id="rIdStyles" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/>'
    ]
    ct_overrides: list[str] = [
        '<Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/>',
        '<Override PartName="/xl/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.styles+xml"/>',
    ]
    sheet_payloads: dict[str, str] = {}

    for idx, (sname, headers, rows) in enumerate(sheets, start=1):
        wb_sheets_xml.append(f'<sheet name="{escape(sname)}" sheetId="{idx}" r:id="rId{idx}"/>')
        wb_rels_xml.append(
            f'<Relationship Id="rId{idx}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet{idx}.xml"/>'
        )
        ct_overrides.append(
            f'<Override PartName="/xl/worksheets/sheet{idx}.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>'
        )

        all_rows = [headers] + rows
        col_widths = [max(14, min(48, max((len(r[c]) for r in all_rows if c < len(r)), default=12) + 4)) for c in range(len(headers))]
        cols_xml = "<cols>" + "".join(
            f'<col min="{c}" max="{c}" width="{w}" customWidth="1"/>' for c, w in enumerate(col_widths, start=1)
        ) + "</cols>"

        row_xml_list: list[str] = []
        for r_idx, r_vals in enumerate(all_rows, start=1):
            style_id = "1" if r_idx == 1 else "0"
            cells_xml = []
            for c_idx, val in enumerate(r_vals, start=1):
                ref = f"{_excel_col_letter(c_idx)}{r_idx}"
                cells_xml.append(
                    f'<c r="{ref}" s="{style_id}" t="inlineStr"><is><t xml:space="preserve">{escape(val)}</t></is></c>'
                )
            row_xml_list.append(f'<row r="{r_idx}">{"".join(cells_xml)}</row>')

        sheet_payloads[f"xl/worksheets/sheet{idx}.xml"] = (
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            '<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">'
            f"{cols_xml}<sheetData>{''.join(row_xml_list)}</sheetData></worksheet>"
        )

    workbook_xml = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<workbook xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" '
        'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">'
        f"<sheets>{''.join(wb_sheets_xml)}</sheets></workbook>"
    )
    wb_rels = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
        + "".join(wb_rels_xml)
        + "</Relationships>"
    )
    root_rels = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
        '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="xl/workbook.xml"/>'
        "</Relationships>"
    )
    content_types = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
        '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
        '<Default Extension="xml" ContentType="application/xml"/>'
        + "".join(ct_overrides)
        + "</Types>"
    )

    out_path.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(out_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        zf.writestr("[Content_Types].xml", content_types)
        zf.writestr("_rels/.rels", root_rels)
        zf.writestr("xl/workbook.xml", workbook_xml)
        zf.writestr("xl/_rels/workbook.xml.rels", wb_rels)
        zf.writestr("xl/styles.xml", styles_xml)
        for path_in_zip, xml_str in sheet_payloads.items():
            zf.writestr(path_in_zip, xml_str)

    return len(sheets)


def collect_md_inputs(raw_paths: list[str]) -> list[Path]:
    out: list[Path] = []
    for rp in raw_paths:
        p = Path(rp)
        if p.is_dir():
            out.extend(sorted(p.rglob("*.md")))
        elif p.is_file() and p.suffix.lower() == ".md":
            out.append(p)
    return out


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Export ITBA Markdown specifications to valid Word (.docx) or multi-sheet Excel (.xlsx) offline."
    )
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--docx", nargs="+", help="One or more Markdown files or directories to export to Word .docx")
    mode.add_argument("--xlsx", nargs="+", help="One or more Markdown files or directories whose tables export to Excel .xlsx")
    parser.add_argument("-o", "--output", required=True, help="Output .docx or .xlsx file path")
    args = parser.parse_args()

    out_path = Path(args.output)
    if args.docx:
        files = collect_md_inputs(args.docx)
        if not files:
            print("[FAIL] No Markdown files found to export.", file=sys.stderr)
            return 1
        blocks = export_markdown_to_docx(files, out_path)
        print(f"[PASS] Exported {len(files)} Markdown file(s) ({blocks} blocks) -> {out_path}")
    else:
        files = collect_md_inputs(args.xlsx)
        if not files:
            print("[FAIL] No Markdown files found to export.", file=sys.stderr)
            return 1
        sheets = export_tables_to_xlsx(files, out_path)
        print(f"[PASS] Exported {sheets} worksheet(s) from {len(files)} Markdown file(s) -> {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
