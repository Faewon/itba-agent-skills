#!/usr/bin/env python3
"""
Deterministic PlantUML Sequence Diagram Validator.

Verifies integration / API sequence diagrams (.puml) for:
1. Valid @startuml and @enduml delimiters.
2. At least 2 participants and >= 2 interaction messages.
3. Balanced control fragments (alt / opt / loop / par / break / critical / group ... end).
4. Balanced explicit lifespan activations (activate <P> ... deactivate/destroy <P>) when used.

Usage:
  python3 scripts/validate_sequence_puml.py examples/ekyc-onboarding/api-sequence.puml
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

PARTICIPANT_RE = re.compile(
    r'^\s*(?:actor|participant|boundary|control|entity|database|collections|queue)\s+(?:"[^"]+"\s+as\s+([A-Za-z0-9_]+)|([A-Za-z0-9_]+))'
)
MSG_RE = re.compile(
    r'^\s*([A-Za-z0-9_"]+)\s*(?:<-+|--+>|<--+|-+>|-+>>|--+>>|<<-+|<<--+|->x|-+\\|-+/)\s*([A-Za-z0-9_"]+)\s*:'
)
BLOCK_OPEN_RE = re.compile(r"^\s*(alt|opt|loop|par|break|critical|group)\b")
BLOCK_END_RE = re.compile(r"^\s*end(?:\s+note|\s+box|\s+ref)?\s*$")
ACTIVATE_RE = re.compile(r"^\s*activate\s+([A-Za-z0-9_]+)")
DEACTIVATE_RE = re.compile(r"^\s*(?:deactivate|destroy)\s+([A-Za-z0-9_]+)")


def validate_sequence_text(text: str) -> tuple[dict, list[str]]:
    errors: list[str] = []
    lines = text.splitlines()

    if not any(ln.strip().startswith("@startuml") for ln in lines):
        errors.append("Missing '@startuml' delimiter.")
    if not any(ln.strip().startswith("@enduml") for ln in lines):
        errors.append("Missing '@enduml' delimiter.")

    participants: set[str] = set()
    msg_count = 0
    block_stack: list[tuple[str, int]] = []
    active_counts: dict[str, int] = {}

    for line_no, raw in enumerate(lines, start=1):
        stripped = raw.strip()
        if not stripped or stripped.startswith("'"):
            continue

        m_part = PARTICIPANT_RE.match(raw)
        if m_part:
            alias = m_part.group(1) or m_part.group(2)
            participants.add(alias)
            continue

        m_open = BLOCK_OPEN_RE.match(raw)
        if m_open:
            block_stack.append((m_open.group(1), line_no))
            continue

        if stripped == "end":
            if not block_stack:
                errors.append(f"Line {line_no}: Unmatched 'end' keyword with no open alt/opt/loop/par/group block.")
            else:
                block_stack.pop()
            continue

        m_act = ACTIVATE_RE.match(raw)
        if m_act:
            p = m_act.group(1)
            active_counts[p] = active_counts.get(p, 0) + 1
            continue

        m_deact = DEACTIVATE_RE.match(raw)
        if m_deact:
            p = m_deact.group(1)
            if active_counts.get(p, 0) <= 0:
                errors.append(f"Line {line_no}: 'deactivate {p}' called without matching prior 'activate {p}'.")
            else:
                active_counts[p] -= 1
            continue

        m_msg = MSG_RE.match(raw)
        if m_msg:
            lhs = m_msg.group(1).strip('"')
            rhs = m_msg.group(2).strip('"')
            participants.add(lhs)
            participants.add(rhs)
            msg_count += 1

    for kw, ln in block_stack:
        errors.append(f"Line {ln}: Unclosed '{kw}' fragment (missing matching 'end').")

    if len(participants) < 2:
        errors.append(f"Sequence diagram requires at least 2 participants (found {len(participants)}).")
    if msg_count < 2:
        errors.append(f"Sequence diagram requires at least 2 interaction messages (found {msg_count}).")

    summary = {
        "participant_count": len(participants),
        "message_count": msg_count,
        "participants": sorted(participants),
    }
    return summary, errors


def validate_sequence_file(path: Path) -> tuple[dict, list[str]]:
    if not path.exists():
        return {}, [f"File not found: {path}"]
    return validate_sequence_text(path.read_text(encoding="utf-8"))


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate PlantUML Sequence Diagram (.puml) files.")
    parser.add_argument("files", nargs="+", help="Path(s) to .puml sequence diagram file(s)")
    args = parser.parse_args()

    exit_code = 0
    for raw in args.files:
        p = Path(raw)
        summary, errors = validate_sequence_file(p)
        if errors:
            exit_code = 1
            print(f"[FAIL] {p}")
            for err in errors:
                print(f"   - {err}")
        else:
            print(
                f"[PASS] {p} (participants={summary['participant_count']}, messages={summary['message_count']})"
            )
    return exit_code


if __name__ == "__main__":
    sys.exit(main())
