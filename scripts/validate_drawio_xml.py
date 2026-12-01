#!/usr/bin/env python3
"""
Deterministic Draw.io (.drawio / mxGraphModel XML) Validator.

Checks:
1. Well-formed XML with <mxfile> -> <diagram> -> <mxGraphModel> -> <root>.
2. Required root cells: <mxCell id="0"/> and <mxCell id="1" parent="0"/>.
3. Globally unique mxCell IDs per diagram.
4. Every vertex="1" cell contains an <mxGeometry> child element.
5. Every edge="1" cell with source/target references existing mxCell IDs.
"""

from __future__ import annotations

import argparse
import sys
import xml.etree.ElementTree as ET
from pathlib import Path


def validate_drawio_xml_text(xml_text: str) -> list[str]:
    errors: list[str] = []
    try:
        root_el = ET.fromstring(xml_text)
    except ET.ParseError as exc:
        return [f"Malformed XML: {exc}"]

    if root_el.tag != "mxfile":
        errors.append(f"Root element must be '<mxfile>', found '<{root_el.tag}>'.")
        return errors

    diagrams = root_el.findall("diagram")
    if not diagrams:
        errors.append("No '<diagram>' element found inside '<mxfile>'.")
        return errors

    for d_idx, diagram in enumerate(diagrams, start=1):
        d_name = diagram.attrib.get("name", f"Diagram-{d_idx}")
        model = diagram.find("mxGraphModel")
        if model is None:
            errors.append(f"[{d_name}] Missing '<mxGraphModel>' element.")
            continue

        graph_root = model.find("root")
        if graph_root is None:
            errors.append(f"[{d_name}] Missing '<root>' element inside '<mxGraphModel>'.")
            continue

        cells = graph_root.findall("mxCell")
        seen_ids: set[str] = set()
        cell_map: dict[str, ET.Element] = {}

        for cell in cells:
            cid = cell.attrib.get("id")
            if not cid:
                errors.append(f"[{d_name}] Found '<mxCell>' missing required 'id' attribute.")
                continue
            if cid in seen_ids:
                errors.append(f"[{d_name}] Duplicate mxCell id: '{cid}'.")
            seen_ids.add(cid)
            cell_map[cid] = cell

        if "0" not in cell_map:
            errors.append(f"[{d_name}] Missing required root cell '<mxCell id=\"0\"/>'.")
        if "1" not in cell_map:
            errors.append(f"[{d_name}] Missing required layer cell '<mxCell id=\"1\" parent=\"0\"/>'.")
        elif cell_map["1"].attrib.get("parent") != "0":
            errors.append(f"[{d_name}] Layer cell '1' must have parent=\"0\".")

        for cid, cell in cell_map.items():
            if cell.attrib.get("vertex") == "1":
                if cell.find("mxGeometry") is None:
                    errors.append(f"[{d_name}] Vertex cell '{cid}' is missing '<mxGeometry>'.")

            if cell.attrib.get("edge") == "1":
                src = cell.attrib.get("source")
                dst = cell.attrib.get("target")
                if src and src not in cell_map:
                    errors.append(f"[{d_name}] Edge '{cid}' references non-existent source='{src}'.")
                if dst and dst not in cell_map:
                    errors.append(f"[{d_name}] Edge '{cid}' references non-existent target='{dst}'.")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Validate Draw.io (.drawio mxGraphModel XML) files for root cells, unique IDs, vertex geometry, and valid edge references."
    )
    parser.add_argument(
        "files",
        nargs="+",
        help="One or more .drawio XML files to validate.",
    )
    args = parser.parse_args()

    total_errors = 0
    for arg in args.files:
        path = Path(arg)
        if not path.exists():
            print(f"[FAIL] File not found: {path}")
            total_errors += 1
            continue
        errs = validate_drawio_xml_text(path.read_text(encoding="utf-8"))
        if errs:
            total_errors += len(errs)
            print(f"[FAIL] {path}")
            for e in errs:
                print(f"   - {e}")
        else:
            print(f"[PASS] {path}")

    return 1 if total_errors else 0


if __name__ == "__main__":
    sys.exit(main())
