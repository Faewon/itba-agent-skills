#!/usr/bin/env python3
"""
Validate all CSV knowledge base datasets in data/.

Checks:
1. Required files exist.
2. Required columns are present.
3. All IDs are non-empty and unique per file.
4. No empty required fields.
5. Valid severity levels in review-checklist.csv.
"""

from __future__ import annotations

import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"

SCHEMA: dict[str, list[str]] = {
    "domains.csv": [
        "id",
        "domain",
        "category",
        "keywords",
        "key_stakeholders",
        "core_objects",
        "channel_split",
        "mandatory_controls",
        "domain_anti_patterns",
    ],
    "nfr-benchmarks.csv": [
        "id",
        "category",
        "keywords",
        "vague_anti_pattern",
        "quantified_target",
        "verification_method",
    ],
    "ba-anti-patterns.csv": [
        "id",
        "stage",
        "keywords",
        "anti_pattern",
        "why_it_fails",
        "correct_practice",
    ],
    "glossary-itba.csv": [
        "id",
        "term_en",
        "term_vi",
        "category",
        "definition_en",
        "definition_vi",
        "commonly_confused_with",
    ],
    "review-checklist.csv": [
        "id",
        "artifact",
        "severity",
        "keywords",
        "check_rule",
        "fail_impact",
    ],
    "babok-tasks.csv": [
        "id",
        "ka",
        "task_name",
        "purpose",
        "inputs",
        "elements",
        "guidelines_tools",
        "techniques",
        "stakeholders",
        "outputs",
        "mapped_skill",
    ],
    "babok-techniques.csv": [
        "id",
        "technique",
        "purpose",
        "elements",
        "strengths",
        "limitations",
        "babok_tasks",
        "mapped_skill",
    ],
    "babok-competencies.csv": [
        "id",
        "category",
        "competency",
        "purpose",
        "effectiveness_measures",
        "applicable_skills",
    ],
    "babok-perspectives.csv": [
        "id",
        "perspective",
        "slug",
        "keywords",
        "change_scope",
        "ba_scope",
        "methodologies",
        "key_techniques",
        "ka_impact",
        "recommended_pipeline",
    ],
}

VALID_SEVERITIES = {"Critical", "Major", "Minor"}


def validate_all_data() -> tuple[int, list[str]]:
    errors: list[str] = []
    total_rows = 0

    for filename, required_cols in SCHEMA.items():
        path = DATA_DIR / filename
        if not path.exists():
            errors.append(f"Missing dataset: data/{filename}")
            continue

        with path.open("r", encoding="utf-8", newline="") as fh:
            reader = csv.DictReader(fh)
            if not reader.fieldnames:
                errors.append(f"Empty CSV header in data/{filename}")
                continue

            missing_cols = [c for c in required_cols if c not in reader.fieldnames]
            if missing_cols:
                errors.append(f"data/{filename} missing columns: {', '.join(missing_cols)}")
                continue

            seen_ids: set[str] = set()
            row_count = 0
            for idx, row in enumerate(reader, start=2):
                row_count += 1
                total_rows += 1
                if None in row:
                    errors.append(
                        f"data/{filename}:{idx} has extra unquoted columns ({len(row[None])} extra); quote fields containing commas."
                    )
                if any(v is None for k, v in row.items() if k is not None):
                    errors.append(f"data/{filename}:{idx} has fewer columns than header.")
                rid = (row.get("id") or "").strip()
                if not rid:
                    errors.append(f"data/{filename}:{idx} missing 'id'.")
                elif rid in seen_ids:
                    errors.append(f"data/{filename}:{idx} duplicate id '{rid}'.")
                seen_ids.add(rid)

                for col in required_cols:
                    if not (row.get(col) or "").strip():
                        errors.append(f"data/{filename}:{idx} empty required field '{col}'.")

                if filename == "review-checklist.csv":
                    sev = (row.get("severity") or "").strip()
                    if sev not in VALID_SEVERITIES:
                        errors.append(
                            f"data/{filename}:{idx} invalid severity '{sev}' (expected {sorted(VALID_SEVERITIES)})."
                        )

            if row_count == 0:
                errors.append(f"data/{filename} contains 0 rows.")

    return total_rows, errors


def main() -> int:
    total_rows, errors = validate_all_data()
    if errors:
        for e in errors:
            print(f"[FAIL] {e}")
        print(f"\nValidated {len(SCHEMA)} datasets ({total_rows} rows) | Errors: {len(errors)}")
        return 1

    print(f"[PASS] All {len(SCHEMA)} CSV datasets valid ({total_rows} total rows) | Errors: 0")
    return 0


if __name__ == "__main__":
    sys.exit(main())
