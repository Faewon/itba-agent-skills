#!/usr/bin/env python3
"""
Deterministic PlantUML State Diagram Graph Auditor.

Checks:
1. Required @startuml / @enduml delimiters.
2. Presence of entry transition ([*] --> ...) and exit transition (... --> [*]).
3. Reachability: every declared/referenced state must be reachable from [*].
4. Termination (No Dead-Ends / Trapped Cycles): every state must have a directed path to [*].
"""

from __future__ import annotations

import argparse
import re
import sys
from collections import defaultdict, deque
from pathlib import Path

START_NODE = "__START__"
END_NODE = "__END__"

TRANSITION_RE = re.compile(
    r"^\s*(\[\*\]|[A-Za-z0-9_]+)\s*-[-\w\[\]#]*>\s*(\[\*\]|[A-Za-z0-9_]+)(?:\s*:.*)?$"
)
STATE_ALIAS_RE = re.compile(r'^\s*state\s+"[^"]+"\s+as\s+([A-Za-z0-9_]+)')
STATE_DECL_RE = re.compile(r"^\s*state\s+([A-Za-z0-9_]+)\b")


def audit_state_puml_text(text: str) -> list[str]:
    errors: list[str] = []
    lines = text.splitlines()

    has_start_tag = any(line.strip().startswith("@startuml") for line in lines)
    has_end_tag = any(line.strip().startswith("@enduml") for line in lines)
    if not has_start_tag:
        errors.append("Missing '@startuml' opening delimiter.")
    if not has_end_tag:
        errors.append("Missing '@enduml' closing delimiter.")

    fwd: dict[str, set[str]] = defaultdict(set)
    rev: dict[str, set[str]] = defaultdict(set)
    states: set[str] = set()
    has_entry = False
    has_exit = False

    for raw in lines:
        stripped = raw.strip()
        if not stripped or stripped.startswith("'") or stripped.startswith("@"):
            continue

        m_alias = STATE_ALIAS_RE.match(stripped)
        if m_alias:
            states.add(m_alias.group(1))
            continue

        m_decl = STATE_DECL_RE.match(stripped)
        if m_decl:
            states.add(m_decl.group(1))
            continue

        m_tr = TRANSITION_RE.match(stripped)
        if not m_tr:
            continue

        src_raw, dst_raw = m_tr.group(1), m_tr.group(2)
        src = START_NODE if src_raw == "[*]" else src_raw
        dst = END_NODE if dst_raw == "[*]" else dst_raw

        if src == START_NODE:
            has_entry = True
        else:
            states.add(src)

        if dst == END_NODE:
            has_exit = True
        else:
            states.add(dst)

        fwd[src].add(dst)
        rev[dst].add(src)

    if not states:
        errors.append("No states or transitions found in PlantUML file.")
        return errors

    if not has_entry:
        errors.append("Missing initial transition from '[*]' (e.g., '[*] --> InitialState').")
    if not has_exit:
        errors.append("Missing terminal transition to '[*]' (e.g., 'FinalState --> [*]').")

    # Forward BFS from START_NODE
    if has_entry:
        reachable: set[str] = set()
        q = deque([START_NODE])
        while q:
            cur = q.popleft()
            for nxt in fwd.get(cur, ()):
                if nxt not in reachable:
                    reachable.add(nxt)
                    q.append(nxt)
        unreachable = sorted(s for s in states if s not in reachable)
        if unreachable:
            errors.append(f"Unreachable state(s) from [*]: {', '.join(unreachable)}")

    # Reverse BFS from END_NODE
    if has_exit:
        can_terminate: set[str] = set()
        q = deque([END_NODE])
        while q:
            cur = q.popleft()
            for prev in rev.get(cur, ()):
                if prev not in can_terminate:
                    can_terminate.add(prev)
                    q.append(prev)
        dead_ends = sorted(s for s in states if s not in can_terminate)
        if dead_ends:
            errors.append(
                f"Dead-end or trapped-cycle state(s) with no path to [*]: {', '.join(dead_ends)}"
            )

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(
        description=(
            "Validate PlantUML State Machine (.puml) files for @startuml/@enduml delimiters, "
            "initial/terminal [*] transitions, reachability, and zero dead-end/trapped states."
        )
    )
    parser.add_argument(
        "files",
        nargs="+",
        help="One or more PlantUML State Diagram (.puml) files to validate",
    )
    args = parser.parse_args()

    total_errors = 0
    for arg in args.files:
        path = Path(arg)
        if not path.exists():
            print(f"[FAIL] File not found: {path}")
            total_errors += 1
            continue
        errs = audit_state_puml_text(path.read_text(encoding="utf-8"))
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
