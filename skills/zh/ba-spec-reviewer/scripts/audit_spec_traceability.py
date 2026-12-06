#!/usr/bin/env python3
"""
Deterministic Cross-Artifact Requirements Traceability Auditor.

Scans Markdown specification files (BRD, SRS, Use Cases, User Stories, UAT Test Cases) and verifies:
1. All FR-xx declared in BRD/SRS files are referenced in downstream UC-xx / US-xx / SYS-xx files
   (flags orphan FR-xx).
2. All BR-xx referenced in downstream files exist in the BRD/SRS (flags broken BR links).
3. When UAT / Test Case files are present (or --require-tc is passed), verifies every FR-xx is
   covered by at least one TC-xx test case.
4. Counts unresolved [TO BE CONFIRMED] / [CẦN XÁC NHẬN] markers (fails in strict sign-off mode).

Usage:
  python3 scripts/audit_spec_traceability.py examples/ekyc-onboarding/
  python3 scripts/audit_spec_traceability.py brd.md use-cases.md uat-cases.md --require-tc
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

FR_RE = re.compile(r"\bFR-\d+\b")
BR_RE = re.compile(r"\bBR-\d+\b")
NFR_RE = re.compile(r"\bNFR-\d+\b")
SYS_RE = re.compile(r"\bSYS-\d+\b")
UC_RE = re.compile(r"\bUC-\d+\b")
US_RE = re.compile(r"\bUS-\d+\b")
TC_RE = re.compile(r"\bTC-\d+\b")
TBC_RE = re.compile(r"\[(?:TO BE CONFIRMED|CẦN XÁC NHẬN|待确认|要確認)\]", re.IGNORECASE)


def collect_md_files(paths: list[str]) -> list[Path]:
    files: list[Path] = []
    for raw in paths:
        p = Path(raw)
        if p.is_dir():
            files.extend(sorted(p.rglob("*.md")))
        elif p.is_file() and p.suffix.lower() == ".md":
            files.append(p)
    return files


def audit_traceability(
    md_files: list[Path],
    allow_tbc: bool = False,
    require_tc: bool = False,
) -> tuple[dict, list[str]]:
    if not md_files:
        return {}, ["No Markdown specification files found to audit."]

    brd_files: list[Path] = []
    downstream_files: list[Path] = []
    uat_files: list[Path] = []

    for f in md_files:
        name_l = f.name.lower()
        if "brd" in name_l:
            brd_files.append(f)
        elif "srs" in name_l:
            brd_files.append(f)
            downstream_files.append(f)
        else:
            downstream_files.append(f)

        if any(tok in name_l for tok in ("uat", "test", "tc")):
            uat_files.append(f)

    if not brd_files:
        brd_files = md_files

    defined_fr: set[str] = set()
    defined_br: set[str] = set()
    defined_nfr: set[str] = set()
    mapped_fr: set[str] = set()
    mapped_br: set[str] = set()
    tested_fr: set[str] = set()
    found_sys: set[str] = set()
    found_uc: set[str] = set()
    found_us: set[str] = set()
    found_tc: set[str] = set()
    tbc_hits: list[str] = []

    non_brd_downstream = [f for f in downstream_files if "brd" not in f.name.lower() and "srs" not in f.name.lower()]

    for f in md_files:
        text = f.read_text(encoding="utf-8")
        for idx, line in enumerate(text.splitlines(), start=1):
            if TBC_RE.search(line):
                tbc_hits.append(f"{f.name}:{idx}")

        found_sys.update(SYS_RE.findall(text))
        found_tc.update(TC_RE.findall(text))

        if "brd" in f.name.lower() or (f in brd_files and not any("brd" in x.name.lower() for x in brd_files)):
            defined_fr.update(FR_RE.findall(text))
            defined_br.update(BR_RE.findall(text))
            defined_nfr.update(NFR_RE.findall(text))
        elif f in brd_files:
            defined_nfr.update(NFR_RE.findall(text))

        if f in non_brd_downstream:
            mapped_fr.update(FR_RE.findall(text))
            mapped_br.update(BR_RE.findall(text))
            found_uc.update(UC_RE.findall(text))
            found_us.update(US_RE.findall(text))

        if f in uat_files:
            tested_fr.update(FR_RE.findall(text))
        elif f in non_brd_downstream and TC_RE.search(text):
            for line in text.splitlines():
                if TC_RE.search(line):
                    tested_fr.update(FR_RE.findall(line))

    errors: list[str] = []
    orphan_fr = sorted(defined_fr - mapped_fr) if non_brd_downstream else []
    unknown_br = sorted(mapped_br - defined_br) if (non_brd_downstream and defined_br) else []
    untested_fr = sorted(defined_fr - tested_fr) if (uat_files or require_tc) else []

    if orphan_fr:
        errors.append(f"Orphan FR-xx not mapped in downstream UC/US/UAT files: {', '.join(orphan_fr)}")
    if unknown_br:
        errors.append(f"Downstream files reference undefined BR-xx: {', '.join(unknown_br)}")
    if require_tc and not found_tc:
        errors.append("Required UAT test cases (TC-xx), but zero TC-xx identifiers were found.")
    if untested_fr:
        errors.append(f"FR-xx missing UAT test coverage (TC-xx): {', '.join(untested_fr)}")
    if tbc_hits and not allow_tbc:
        errors.append(
            f"Unresolved [TO BE CONFIRMED]/[CẦN XÁC NHẬN] markers ({len(tbc_hits)}): {', '.join(tbc_hits[:8])}"
        )

    summary = {
        "files_scanned": len(md_files),
        "defined_fr": sorted(defined_fr),
        "defined_br": sorted(defined_br),
        "defined_nfr": sorted(defined_nfr),
        "mapped_fr": sorted(mapped_fr),
        "tested_fr": sorted(tested_fr),
        "found_sys": sorted(found_sys),
        "found_uc": sorted(found_uc),
        "found_us": sorted(found_us),
        "found_tc": sorted(found_tc),
        "orphan_fr": orphan_fr,
        "untested_fr": untested_fr,
        "tbc_count": len(tbc_hits),
    }
    return summary, errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit cross-artifact BA requirements traceability.")
    parser.add_argument("paths", nargs="+", help="Spec directory or Markdown files")
    parser.add_argument(
        "--allow-tbc",
        action="store_true",
        help="Do not fail on unresolved [TO BE CONFIRMED] / [CẦN XÁC NHẬN] markers (draft mode)",
    )
    parser.add_argument(
        "--require-tc",
        action="store_true",
        help="Require every FR-xx to be covered by at least one UAT Test Case (TC-xx)",
    )
    args = parser.parse_args()

    md_files = collect_md_files(args.paths)
    summary, errors = audit_traceability(
        md_files, allow_tbc=args.allow_tbc, require_tc=args.require_tc
    )

    if summary:
        print(
            f"Scanned {summary['files_scanned']} Markdown file(s) | "
            f"FR={len(summary['defined_fr'])} | BR={len(summary['defined_br'])} | "
            f"NFR={len(summary['defined_nfr'])} | SYS={len(summary['found_sys'])} | "
            f"UC={len(summary['found_uc'])} | US={len(summary['found_us'])} | "
            f"TC={len(summary['found_tc'])} | Unresolved TBC={summary['tbc_count']}"
        )

    if errors:
        for e in errors:
            print(f"[FAIL] {e}")
        return 1

    print("[PASS] Requirements traceability audit passed with 0 errors.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
