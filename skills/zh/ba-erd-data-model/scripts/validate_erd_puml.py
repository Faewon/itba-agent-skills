#!/usr/bin/env python3
"""
Deterministic PlantUML Crow's Foot ERD Validator.

Checks Logical/Physical ERD (.puml) files for:
1. Valid @startuml and @enduml delimiters.
2. Declared entity blocks (`entity "Name" as alias { ... }` or `entity Name { ... }`).
3. Every entity declares at least one Primary Key attribute (`* col` before `--` or `<<PK>>` / `[PK]`).
4. Valid Crow's Foot relationships referencing declared entities (no typo/undeclared endpoints).
5. Zero orphan entities (when >1 entity exists, every entity participates in >=1 relationship).
6. Domain guardrails:
   - Rejects unresolved direct Many-to-Many relationships (`}o--o{`, `}|--|{`, etc.) without a junction entity.
   - Rejects FLOAT/DOUBLE data types on monetary columns (enforces DECIMAL/NUMERIC).

Usage:
  python3 scripts/validate_erd_puml.py examples/ekyc-onboarding/erd.puml
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ENTITY_HEADER_RE = re.compile(
    r'^\s*entity\s+(?:"([^"]+)"\s+as\s+([A-Za-z0-9_]+)|([A-Za-z0-9_]+))\s*\{\s*$'
)
REL_RE = re.compile(
    r"^\s*([A-Za-z0-9_]+)\s+"
    r"(\|o|\|\||\}o|\}\||o\||o\{|\|\{)"
    r"[\-\.]+"
    r"(o\||\|\||o\{|\|\{|\|o|\}o|\}\|)"
    r"\s+([A-Za-z0-9_]+)(?:\s*:\s*(.*))?$"
)
MONEY_COL_RE = re.compile(
    r"(?:^|[^A-Za-z0-9])(amount|balance|price|fee|total|subtotal|principal|interest|limit_amount|so_du|so_tien|phi|don_gia|tong_tien|han_muc)(?:$|[^A-Za-z0-9])",
    re.IGNORECASE,
)
FLOAT_TYPE_RE = re.compile(r"\b(float|double|real)\b", re.IGNORECASE)
MANY_LEFT = {"}o", "}|", "o{", "|{"}
MANY_RIGHT = {"o{", "|{", "}o", "}|"}


def validate_erd_text(text: str) -> tuple[dict, list[str]]:
    errors: list[str] = []
    lines = text.splitlines()

    has_start = any(ln.strip().startswith("@startuml") for ln in lines)
    has_end = any(ln.strip().startswith("@enduml") for ln in lines)
    if not has_start:
        errors.append("Missing '@startuml' delimiter.")
    if not has_end:
        errors.append("Missing '@enduml' delimiter.")

    entities: dict[str, dict] = {}
    relationships: list[tuple[str, str, str, str]] = []

    current_entity: str | None = None
    above_separator = True

    for line_no, raw in enumerate(lines, start=1):
        stripped = raw.strip()
        if not stripped or stripped.startswith("'") or stripped.startswith("skinparam") or stripped.startswith("hide ") or stripped.startswith("title "):
            continue

        if current_entity is not None:
            if stripped == "}":
                current_entity = None
                continue
            if stripped in ("--", "---", "..", "=="):
                above_separator = False
                continue

            entities[current_entity]["columns"].append(stripped)
            is_pk = (
                stripped.startswith("*")
                or "<<PK>>" in stripped.upper()
                or "[PK]" in stripped.upper()
                or re.search(r"\bPK\b", stripped) is not None
            )
            if is_pk and (above_separator or "<<PK>>" in stripped.upper() or "[PK]" in stripped.upper()):
                entities[current_entity]["has_pk"] = True

            if MONEY_COL_RE.search(stripped) and FLOAT_TYPE_RE.search(stripped):
                errors.append(
                    f"Line {line_no} ({current_entity}): Monetary column uses FLOAT/DOUBLE ('{stripped}'); use DECIMAL(19,4) instead."
                )
            continue

        m_ent = ENTITY_HEADER_RE.match(raw)
        if m_ent:
            alias = m_ent.group(2) or m_ent.group(3)
            label = m_ent.group(1) or alias
            if alias in entities:
                errors.append(f"Line {line_no}: Duplicate entity identifier '{alias}'.")
            entities[alias] = {"label": label, "has_pk": False, "columns": []}
            current_entity = alias
            above_separator = True
            continue

        m_rel = REL_RE.match(raw)
        if m_rel:
            left_ent, left_card, right_card, right_ent, _ = m_rel.groups()
            relationships.append((left_ent, left_card, right_card, right_ent))
            if left_card in MANY_LEFT and right_card in MANY_RIGHT:
                errors.append(
                    f"Line {line_no}: Unresolved Many-to-Many relationship '{left_ent} {left_card}--{right_card} {right_ent}'; decompose with an associative junction entity."
                )

    if current_entity is not None:
        errors.append(f"Unclosed entity block for '{current_entity}' (missing '}}').")

    if not entities:
        errors.append("No 'entity ... { ... }' blocks found in ERD.")

    for alias, meta in entities.items():
        if not meta["has_pk"]:
            errors.append(f"Entity '{alias}' is missing a Primary Key attribute ('* id ... <<PK>>').")

    connected: set[str] = set()
    for left_ent, _, _, right_ent in relationships:
        if left_ent not in entities:
            errors.append(f"Relationship references undeclared entity '{left_ent}'.")
        else:
            connected.add(left_ent)
        if right_ent not in entities:
            errors.append(f"Relationship references undeclared entity '{right_ent}'.")
        else:
            connected.add(right_ent)

    if len(entities) > 1:
        orphans = sorted(set(entities.keys()) - connected)
        if orphans:
            errors.append(f"Orphan entities with zero Crow's Foot relationships: {', '.join(orphans)}")

    summary = {
        "entity_count": len(entities),
        "relationship_count": len(relationships),
        "entities": sorted(entities.keys()),
    }
    return summary, errors


def validate_erd_file(path: Path) -> tuple[dict, list[str]]:
    if not path.exists():
        return {}, [f"File not found: {path}"]
    return validate_erd_text(path.read_text(encoding="utf-8"))


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate PlantUML Crow's Foot Logical ERD (.puml) files.")
    parser.add_argument("files", nargs="+", help="Path(s) to .puml ERD file(s)")
    args = parser.parse_args()

    exit_code = 0
    for raw in args.files:
        p = Path(raw)
        summary, errors = validate_erd_file(p)
        if errors:
            exit_code = 1
            print(f"[FAIL] {p}")
            for err in errors:
                print(f"   - {err}")
        else:
            print(
                f"[PASS] {p} (entities={summary['entity_count']}, relationships={summary['relationship_count']})"
            )
    return exit_code


if __name__ == "__main__":
    sys.exit(main())
