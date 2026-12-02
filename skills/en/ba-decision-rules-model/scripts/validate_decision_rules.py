#!/usr/bin/env python3
"""
Deterministic Validator for BABOK v3 Business Rules, DMN Decision Tables & DFD/Concept Specs.

Checks:
1. Presence of BR-xx Business Rules explicitly classified as Definitional and/or Behavioural.
2. Presence of DMN-xx Decision Table with a valid Hit Policy (Unique/First/Priority/Any/Collect/Rule Order),
   explicit Input and Output columns, and >= 2 decision rows.
3. Presence of Concept Model (Noun/Verb concepts) or Data Flow Diagram elements (External, Process, Data Store, Data Flow).
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

BR_RE = re.compile(r"\bBR-\d+\b")
DMN_RE = re.compile(r"\bDMN-\d+\b")
RULE_TYPE_RE = re.compile(r"\b(?:definitional|behavioural|behavioral)\b", re.IGNORECASE)
HIT_POLICY_RE = re.compile(
    r"hit\s+policy\s*[:\-*` ]+\s*`?(Unique|First|Priority|Any|Collect|Rule\s+Order)`?",
    re.IGNORECASE,
)
DFD_ELEMENTS = ("External", "Process", "Data Store", "Data Flow")
CONCEPT_RE = re.compile(r"(?:noun\s+concept|verb\s+concept|concept\s+model)", re.IGNORECASE)
SEP_RE = re.compile(r"^:?-+:?$")


def split_row(line: str) -> list[str]:
    return [c.strip() for c in line.strip().strip("|").split("|")]


def parse_tables(text: str) -> list[tuple[list[str], list[list[str]]]]:
    tables = []
    lines = text.splitlines()
    i = 0
    while i < len(lines) - 1:
        if "|" in lines[i] and "|" in lines[i + 1]:
            h = split_row(lines[i])
            sep = split_row(lines[i + 1])
            if len(h) >= 3 and len(h) == len(sep) and all(SEP_RE.match(c.replace(" ", "")) for c in sep):
                rows = []
                j = i + 2
                while j < len(lines) and lines[j].strip().startswith("|"):
                    rows.append(split_row(lines[j]))
                    j += 1
                tables.append((h, rows))
                i = j
                continue
        i += 1
    return tables


def validate_decision_doc(path: Path) -> list[str]:
    if not path.is_file():
        return [f"File not found: {path}"]
    text = path.read_text(encoding="utf-8")
    errors: list[str] = []

    if not BR_RE.search(text):
        errors.append("Missing traceable Business Rule IDs ('BR-xx').")
    if not RULE_TYPE_RE.search(text):
        errors.append("Missing BABOK 10.9 Business Rule classification ('Definitional' / 'Behavioural').")
    if not DMN_RE.search(text):
        errors.append("Missing DMN Decision Table identifier ('DMN-xx').")
    if not HIT_POLICY_RE.search(text):
        errors.append("Missing valid DMN Hit Policy declaration (Unique, First, Priority, Any, Collect, or Rule Order).")

    dmn_tbl = None
    for headers, rows in parse_tables(text):
        joined = " | ".join(h.lower() for h in headers)
        if "input" in joined and "output" in joined:
            dmn_tbl = (headers, rows)
            break
    if not dmn_tbl:
        errors.append("Missing DMN Decision Table with explicit 'Input:' and 'Output:' columns.")
    elif len(dmn_tbl[1]) < 2:
        errors.append(f"DMN Decision Table has only {len(dmn_tbl[1])} rule row(s); define at least 2 decision rules.")

    has_dfd = all(re.search(rf"\b{el}", text, re.IGNORECASE) for el in DFD_ELEMENTS)
    has_concept = bool(CONCEPT_RE.search(text))
    if not (has_dfd or has_concept):
        errors.append("Missing Data Flow Diagram (External, Process, Data Store, Data Flow) or Concept Model section.")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate a BABOK v3 Business Rules, DMN & DFD Markdown file.")
    parser.add_argument("path", help="Path to Decision Rules & DMN Markdown file")
    args = parser.parse_args()
    errs = validate_decision_doc(Path(args.path))
    if errs:
        for e in errs:
            print(f"[FAIL] {e}")
        return 1
    print(f"[PASS] {args.path} — Decision Rules & DMN validation passed with 0 errors.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
