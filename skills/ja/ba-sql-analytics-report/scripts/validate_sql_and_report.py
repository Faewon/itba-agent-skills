#!/usr/bin/env python3
"""
Deterministic Linter for BA Diagnostic/Reconciliation SQL & BI Report Specifications.

Accepts one or more `.sql` and/or `.md` files and validates:
1. SQL Safety & Accuracy Guardrails (across `.sql` files and ```sql code blocks in `.md`):
   - Flags `SELECT *` without `LIMIT` / `FETCH FIRST` / `TOP` in non-CTE queries.
   - Flags `JOIN` clauses missing an `ON` or `USING` condition (excluding explicit `CROSS JOIN`).
   - Flags floating-point casts (`FLOAT`, `REAL`, `DOUBLE`) on monetary sums or amounts.
   - Flags destructive DML/DDL (`DROP`, `TRUNCATE`, `DELETE FROM`, `UPDATE ... SET`) in diagnostic SQL.
2. BI / Operational Report Specification Completeness (for `.md` report specs):
   - Verifies `RPT-xx` and/or `KPI-xx` identifiers exist.
   - Verifies Formula (`Formula`, `Numerator`, `Denominator`, `Công thức`, `Tử số`, `Mẫu số`) is specified.
   - Verifies Cut-off Window (`T+0`, `T+1`, `EOD`, `Cut-off`, `Khóa sổ`, `Chốt sổ`) AND Timezone
     (`UTC`, `GMT`, `Asia/`, `Timezone`, `Múi giờ`) are explicitly defined.

Exit codes:
  0 = PASS
  1 = FAIL
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

SQL_FENCE_RE = re.compile(r"```sql\s*\n(.*?)```", re.IGNORECASE | re.DOTALL)
LINE_COMMENT_RE = re.compile(r"--[^\n]*")
BLOCK_COMMENT_RE = re.compile(r"/\*.*?\*/", re.DOTALL)

CTE_NAME_RE = re.compile(r"(?:\bWITH\b|,)\s*([a-zA-Z_][a-zA-Z0-9_]*)\s+AS\s*\(", re.IGNORECASE)
SELECT_STAR_FROM_RE = re.compile(
    r"\bSELECT\s+(?:DISTINCT\s+)?\*\s+FROM\s+([a-zA-Z0-9_.`\"\[\]]+)",
    re.IGNORECASE,
)
LIMIT_CLAUSE_RE = re.compile(
    r"\b(?:LIMIT\s+\d+|FETCH\s+(?:FIRST|NEXT)\s+\d+|TOP\s+\(?\d+\)?)\b",
    re.IGNORECASE,
)

# Matches JOIN target table and inspects text up to the next clause/join boundary
JOIN_CLAUSE_RE = re.compile(
    r"(?<!\bCROSS\s)(?<!\bNATURAL\s)\bJOIN\s+[a-zA-Z0-9_.`\"\[\]]+(?:\s+(?:AS\s+)?(?!(?:ON|USING)\b)[a-zA-Z0-9_]+)?"
    r"(.*?)(?=\b(?:LEFT|RIGHT|INNER|FULL|CROSS|NATURAL)?\s*JOIN\b|\bWHERE\b|\bGROUP\s+BY\b|"
    r"\bHAVING\b|\bORDER\s+BY\b|\bLIMIT\b|\bUNION\b|;|$)",
    re.IGNORECASE | re.DOTALL,
)
ON_OR_USING_RE = re.compile(r"\b(?:ON|USING)\b", re.IGNORECASE)

FLOAT_CAST_RE = re.compile(
    r"(?:CAST\s*\([^)]*\bAS\s+(?:FLOAT\d*|REAL|DOUBLE(?:\s+PRECISION)?)\b|"
    r"::\s*(?:float\d*|real|double(?:\s+precision)?)\b)",
    re.IGNORECASE,
)
MONEY_CONTEXT_RE = re.compile(
    r"\b(?:SUM|AVG|amount|amt|balance|fee|price|total|revenue|ledger|credit|debit|vnd|usd|"
    r"so_tien|số_tiền|tong_tien|doanh_thu|so_du)\b",
    re.IGNORECASE,
)

MUTATING_SQL_RE = re.compile(
    r"^\s*(?:DROP\s+TABLE|TRUNCATE\s+TABLE|DELETE\s+FROM|UPDATE\s+[a-zA-Z0-9_.]+\s+SET)\b",
    re.IGNORECASE | re.MULTILINE,
)

RPT_ID_RE = re.compile(r"\bRPT-\d+\b")
KPI_ID_RE = re.compile(r"\bKPI-\d+\b")
FORMULA_RE = re.compile(
    r"(?:\bformula\b|\bnumerator\b|\bdenominator\b|\bNULLIF\b|công thức|tử số|mẫu số|公式|分子|分母|計算式)",
    re.IGNORECASE,
)
CUTOFF_RE = re.compile(
    r"(?:\bT\+[012]\b|\bEOD\b|cut-?off|khóa sổ|chốt sổ|23:59:59|snapshot|日终|截止时间|关账|締め処理|カットオフ)",
    re.IGNORECASE,
)
TIMEZONE_RE = re.compile(
    r"(?:\bUTC[+-]?\d*|\bGMT[+-]?\d*|\bJST\b|\bCST\b|Asia/[A-Za-z_]+|\btimezone\b|múi giờ|时区|タイムゾーン)",
    re.IGNORECASE,
)


def strip_sql_comments(sql: str) -> str:
    no_block = BLOCK_COMMENT_RE.sub(" ", sql)
    return LINE_COMMENT_RE.sub(" ", no_block)


def strip_cte_definitions(sql: str) -> tuple[str, set[str]]:
    """Return (outer_query_sql, set_of_cte_names) by peeling balanced WITH (...) blocks."""
    cte_names = {m.group(1).lower() for m in CTE_NAME_RE.finditer(sql)}
    stripped = sql.lstrip()
    if not re.match(r"^WITH\b", stripped, re.IGNORECASE):
        return sql, cte_names

    idx = 4  # after 'WITH'
    n = len(stripped)
    while idx < n:
        as_match = re.search(r"\bAS\s*\(", stripped[idx:], re.IGNORECASE)
        if not as_match:
            break
        open_paren = idx + as_match.end() - 1
        depth = 0
        pos = open_paren
        while pos < n:
            ch = stripped[pos]
            if ch == "(":
                depth += 1
            elif ch == ")":
                depth -= 1
                if depth == 0:
                    pos += 1
                    break
            pos += 1
        idx = pos
        while idx < n and stripped[idx].isspace():
            idx += 1
        if idx < n and stripped[idx] == ",":
            idx += 1
            continue
        break

    return stripped[idx:], cte_names


def lint_sql_block(sql_text: str, label: str) -> tuple[list[str], int]:
    errors: list[str] = []
    cleaned = strip_sql_comments(sql_text)
    statements = [s.strip() for s in cleaned.split(";") if s.strip()]

    for stmt_idx, stmt in enumerate(statements, start=1):
        loc = f"{label} (statement #{stmt_idx})"

        if MUTATING_SQL_RE.search(stmt):
            errors.append(f"{loc}: Mutating DML/DDL detected; BA diagnostic SQL must be read-only.")

        outer_sql, cte_names = strip_cte_definitions(stmt)
        has_limit = bool(LIMIT_CLAUSE_RE.search(outer_sql))

        for star_match in SELECT_STAR_FROM_RE.finditer(outer_sql):
            source_table = star_match.group(1).strip("`\"[]").lower()
            if source_table not in cte_names and not has_limit:
                errors.append(
                    f"{loc}: Unsafe 'SELECT * FROM {source_table}' without LIMIT in non-CTE query."
                )

        # Also check inside full statement for JOINs without ON/USING
        for join_match in JOIN_CLAUSE_RE.finditer(stmt):
            predicate_segment = join_match.group(1)
            if not ON_OR_USING_RE.search(predicate_segment):
                errors.append(
                    f"{loc}: JOIN clause missing explicit 'ON' or 'USING' join condition (Cartesian risk)."
                )

        # Check FLOAT/REAL/DOUBLE casts on monetary calculations
        for float_match in FLOAT_CAST_RE.finditer(stmt):
            window_start = max(0, float_match.start() - 80)
            window_end = min(len(stmt), float_match.end() + 80)
            surrounding = stmt[window_start:window_end]
            if MONEY_CONTEXT_RE.search(surrounding):
                errors.append(
                    f"{loc}: Floating-point cast ('{float_match.group(0).strip()}') used near monetary/SUM expression; use DECIMAL/NUMERIC."
                )

    return errors, len(statements)


def validate_markdown_spec(md_text: str, label: str) -> tuple[list[str], dict]:
    errors: list[str] = []
    rpt_ids = sorted(set(RPT_ID_RE.findall(md_text)))
    kpi_ids = sorted(set(KPI_ID_RE.findall(md_text)))

    if not rpt_ids and not kpi_ids:
        errors.append(
            f"{label}: Missing traceable report/metric identifiers ('RPT-01', 'KPI-01', ...)."
        )

    if not FORMULA_RE.search(md_text):
        errors.append(
            f"{label}: Missing explicit Formula / Numerator-Denominator definition for RPT-xx / KPI-xx."
        )

    if not CUTOFF_RE.search(md_text):
        errors.append(
            f"{label}: Missing Cut-off Window specification (e.g., 'T+0', 'T+1 EOD', '23:59:59')."
        )

    if not TIMEZONE_RE.search(md_text):
        errors.append(
            f"{label}: Missing explicit Timezone specification (e.g., 'UTC+07:00', 'Asia/Ho_Chi_Minh')."
        )

    sql_blocks = SQL_FENCE_RE.findall(md_text)
    total_stmts = 0
    for idx, block in enumerate(sql_blocks, start=1):
        sql_errs, cnt = lint_sql_block(block, f"{label} [sql-block #{idx}]")
        errors.extend(sql_errs)
        total_stmts += cnt

    return errors, {
        "rpt_count": len(rpt_ids),
        "kpi_count": len(kpi_ids),
        "sql_statements": total_stmts,
    }


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Lint BA Diagnostic/Reconciliation SQL (.sql) and BI/Operational Report Specs (.md)."
    )
    parser.add_argument(
        "paths",
        nargs="+",
        help="One or more .sql query files and/or .md report specification files",
    )
    args = parser.parse_args()

    all_errors: list[str] = []
    total_rpt = 0
    total_kpi = 0
    total_sql_stmts = 0

    for raw in args.paths:
        p = Path(raw)
        if not p.is_file():
            all_errors.append(f"File not found: {p}")
            continue

        content = p.read_text(encoding="utf-8")
        if p.suffix.lower() == ".sql":
            errs, stmts = lint_sql_block(content, p.name)
            all_errors.extend(errs)
            total_sql_stmts += stmts
        else:
            errs, meta = validate_markdown_spec(content, p.name)
            all_errors.extend(errs)
            total_rpt += meta["rpt_count"]
            total_kpi += meta["kpi_count"]
            total_sql_stmts += meta["sql_statements"]

    print(
        f"Validated {len(args.paths)} file(s) | RPT-xx={total_rpt} | "
        f"KPI-xx={total_kpi} | SQL Statements={total_sql_stmts}"
    )

    if all_errors:
        for err in all_errors:
            print(f"[FAIL] {err}")
        return 1

    print("[PASS] BA SQL & Report Specification validation passed with 0 errors.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
