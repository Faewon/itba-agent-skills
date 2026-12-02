#!/usr/bin/env python3
"""
Deterministic Validator for Self-Contained Low-Fidelity HTML Wireframe Prototypes.

Checks:
1. Valid HTML5 document header (<!DOCTYPE html>) and closing </html>.
2. Presence of a traceable Screen ID ('SCR-01', ...).
3. Presence of all 5 interactive UI state panels (data-state="success|empty|loading|error|readonly").
4. Zero external CDN dependencies (<script src="http..."> or <link href="http...">) so wireframes work offline.

Usage:
  python3 scripts/validate_wireframe_html.py templates/wireframe-template.html
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

SCR_RE = re.compile(r"\bSCR-\d+\b")
EXT_ASSET_RE = re.compile(r"<(?:script|link)\b[^>]*(?:src|href)\s*=\s*['\"]https?://", re.IGNORECASE)
REQUIRED_STATES = ("success", "empty", "loading", "error", "readonly")


def validate_wireframe(path: Path) -> tuple[dict, list[str]]:
    if not path.is_file():
        return {}, [f"File not found: {path}"]

    text = path.read_text(encoding="utf-8")
    errors: list[str] = []

    if "<!doctype html>" not in text.lower():
        errors.append("Missing '<!DOCTYPE html>' declaration.")
    if "</html>" not in text.lower():
        errors.append("Missing closing '</html>' tag.")

    scr_ids = sorted(set(SCR_RE.findall(text)))
    if not scr_ids:
        errors.append("Missing traceable Screen ID ('SCR-01', ...) in wireframe.")

    found_states: list[str] = []
    for st in REQUIRED_STATES:
        if re.search(rf'data-state\s*=\s*["\']{st}["\']', text, re.IGNORECASE):
            found_states.append(st)
        else:
            errors.append(f"Missing mandatory UI state panel: data-state=\"{st}\".")

    if EXT_ASSET_RE.search(text):
        errors.append("External HTTP/HTTPS CDN <script>/<link> detected; BA wireframes must be 100% offline self-contained.")

    summary = {"screen_ids": scr_ids, "states_found": len(found_states)}
    return summary, errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate an offline interactive Low-Fi HTML Wireframe prototype.")
    parser.add_argument("path", help="Path to the .html wireframe file")
    args = parser.parse_args()

    summary, errors = validate_wireframe(Path(args.path))
    if summary:
        print(
            f"Scanned '{args.path}' | Screens={','.join(summary['screen_ids']) or 'None'} | "
            f"UI States={summary['states_found']}/5"
        )
    if errors:
        for e in errors:
            print(f"[FAIL] {e}")
        return 1

    print("[PASS] Low-Fi HTML Wireframe validation passed with 0 errors.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
