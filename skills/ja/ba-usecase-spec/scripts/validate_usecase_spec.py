#!/usr/bin/env python3
"""
Deterministic Use Case Specification & PlantUML Use Case Diagram Validator.

Checks:
1. Markdown Use Case Spec (.md):
   - Presence of at least one UC-xx identifier (e.g., UC-01).
   - Required specification fields in every UC-xx section (EN or VI):
     * Actor / Tác nhân
     * Trigger / Kích hoạt
     * Pre-Condition / Tiền điều kiện (or Điều kiện tiên quyết)
     * Post-Condition / Hậu điều kiện (or Điều kiện sau)
     * Main Flow / Basic Flow / Luồng chính
     * Exception / Ngoại lệ
   - Embedded ```plantuml / ```puml blocks are audited with the PlantUML rules below.
2. PlantUML Use Case Diagram (.puml or embedded block):
   - Valid @startuml / @enduml delimiters.
   - Flags UML anti-pattern: <<include>> pointing to Login / Sign In / Đăng nhập.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

UC_ID_RE = re.compile(r"\bUC-\d+\b")
HEADING_RE = re.compile(r"^(#{1,4})\s+(.*)$")
PUML_FENCE_RE = re.compile(r"```(?:plantuml|puml)\s*\n(.*?)```", re.DOTALL | re.IGNORECASE)

REQUIRED_FIELDS: list[tuple[str, re.Pattern[str]]] = [
    ("Actor / Tác nhân", re.compile(r"(?:\bactor\b|\bactors\b|tác\s+nhân|参与者|アクター)", re.IGNORECASE)),
    ("Trigger / Kích hoạt", re.compile(r"(?:\btrigger\b|kích\s+hoạt|触发条件|触发器|トリガー)", re.IGNORECASE)),
    (
        "Pre-Condition / Tiền điều kiện",
        re.compile(
            r"(?:pre[- ]?condition|tiền\s+điều\s+kiện|điều\s+kiện\s+tiên\s+quyết|前置条件|事前条件)",
            re.IGNORECASE,
        ),
    ),
    (
        "Post-Condition / Hậu điều kiện",
        re.compile(
            r"(?:post[- ]?condition|hậu\s+điều\s+kiện|điều\s+kiện\s+sau|后置条件|事後条件)",
            re.IGNORECASE,
        ),
    ),
    (
        "Main Flow / Luồng chính",
        re.compile(r"(?:main\s+flow|basic\s+flow|luồng\s+chính|主流程|基本流程|基本フロー|メインフロー)", re.IGNORECASE),
    ),
    (
        "Exception / Ngoại lệ",
        re.compile(r"(?:\bexception\b|ngoại\s+lệ|异常流程|异常|例外フロー|例外)", re.IGNORECASE),
    ),
]

UC_ALIAS_QUOTED_RE = re.compile(
    r'^\s*usecase\s+"([^"]+)"\s+as\s+([A-Za-z0-9_]+)', re.IGNORECASE
)
UC_ALIAS_PAREN_RE = re.compile(
    r"^\s*(?:usecase\s+)?\(([^)]+)\)\s+as\s+([A-Za-z0-9_]+)", re.IGNORECASE
)
INCLUDE_FWD_RE = re.compile(
    r"^\s*(.+?)\s*[.-]+>\s*(.+?)\s*:\s*<<\s*include\s*>>", re.IGNORECASE
)
INCLUDE_REV_RE = re.compile(
    r"^\s*(.+?)\s*<[.-]+\s*(.+?)\s*:\s*<<\s*include\s*>>", re.IGNORECASE
)
LOGIN_TOKEN_RE = re.compile(
    r"(?:\blog\s*[-_]?\s*in\b|\bsign\s*[-_]?\s*in\b|đăng\s*nhập|\bdang\s*[-_]?\s*nhap\b|登录|登入|ログイン)",
    re.IGNORECASE,
)


def extract_uc_sections(md_text: str) -> list[tuple[str, str]]:
    """Split Markdown into (uc_id, section_text) blocks, or fallback to whole document."""
    lines = md_text.splitlines()
    uc_headings: list[tuple[int, int, str]] = []
    for idx, line in enumerate(lines):
        m_h = HEADING_RE.match(line)
        if not m_h:
            continue
        level = len(m_h.group(1))
        title = m_h.group(2)
        m_uc = UC_ID_RE.search(title)
        if m_uc:
            uc_headings.append((idx, level, m_uc.group(0)))

    if not uc_headings:
        found = sorted(set(UC_ID_RE.findall(md_text)))
        if not found:
            return []
        return [(", ".join(found), md_text)]

    min_level = min(level for _, level, _ in uc_headings)
    primary_uc_headings = [(idx, level, uc_id) for idx, level, uc_id in uc_headings if level == min_level]

    sections: list[tuple[str, str]] = []
    for pos, (start_idx, level, uc_id) in enumerate(primary_uc_headings):
        end_idx = len(lines)
        for scan_idx in range(start_idx + 1, len(lines)):
            m_next = HEADING_RE.match(lines[scan_idx])
            if m_next and len(m_next.group(1)) <= level:
                end_idx = scan_idx
                break
        sections.append((uc_id, "\n".join(lines[start_idx:end_idx])))
    return sections


def audit_usecase_puml_text(puml_text: str, require_delimiters: bool = True) -> list[str]:
    errors: list[str] = []
    lines = puml_text.splitlines()

    if require_delimiters:
        if not any(line.strip().startswith("@startuml") for line in lines):
            errors.append("Missing '@startuml' opening delimiter in Use Case PlantUML.")
        if not any(line.strip().startswith("@enduml") for line in lines):
            errors.append("Missing '@enduml' closing delimiter in Use Case PlantUML.")

    alias_to_label: dict[str, str] = {}
    for raw in lines:
        stripped = raw.strip()
        if not stripped or stripped.startswith("'"):
            continue
        m_q = UC_ALIAS_QUOTED_RE.match(stripped)
        if m_q:
            alias_to_label[m_q.group(2)] = m_q.group(1)
            continue
        m_p = UC_ALIAS_PAREN_RE.match(stripped)
        if m_p:
            alias_to_label[m_p.group(2)] = m_p.group(1)

    for lineno, raw in enumerate(lines, start=1):
        stripped = raw.strip()
        if not stripped or stripped.startswith("'"):
            continue
        if "<<include>>" not in stripped.lower().replace(" ", ""):
            continue

        target_raw: str | None = None
        m_fwd = INCLUDE_FWD_RE.match(stripped)
        if m_fwd:
            target_raw = m_fwd.group(2).strip()
        else:
            m_rev = INCLUDE_REV_RE.match(stripped)
            if m_rev:
                target_raw = m_rev.group(1).strip()

        if target_raw is not None:
            cleaned = target_raw.strip().strip('"').strip("()")
            resolved = alias_to_label.get(cleaned, "")
            probe = f"{cleaned} {resolved}".strip()
            if LOGIN_TOKEN_RE.search(probe):
                errors.append(
                    f"Line {lineno}: Anti-pattern '<<include>>' pointing to Login/Đăng nhập "
                    f"('{probe}'). Move authentication to Pre-Condition instead."
                )

    return errors


def audit_usecase_md_text(md_text: str) -> list[str]:
    errors: list[str] = []
    sections = extract_uc_sections(md_text)
    if not sections:
        errors.append("No Use Case ID matching 'UC-\\d+' (e.g., UC-01) found in Markdown file.")
        return errors

    for uc_id, section_text in sections:
        for field_label, pattern in REQUIRED_FIELDS:
            if not pattern.search(section_text):
                errors.append(f"[{uc_id}] Missing required field: {field_label}.")

    for idx, m_puml in enumerate(PUML_FENCE_RE.finditer(md_text), start=1):
        block = m_puml.group(1)
        require_delim = "@startuml" in block or "@enduml" in block
        puml_errs = audit_usecase_puml_text(block, require_delimiters=require_delim)
        for e in puml_errs:
            errors.append(f"[Embedded PlantUML #{idx}] {e}")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(
        description=(
            "Validate Markdown Use Case Specifications (UC-xx IDs and mandatory EN/VI fields) "
            "and optional PlantUML Use Case Diagrams (flags <<include>> Login anti-pattern)."
        )
    )
    parser.add_argument(
        "files",
        nargs="+",
        help="Markdown Use Case Spec (.md) and/or PlantUML Use Case Diagram (.puml) files",
    )
    args = parser.parse_args()

    total_errors = 0
    for raw in args.files:
        path = Path(raw)
        if not path.exists() or not path.is_file():
            print(f"[FAIL] File not found: {path}")
            total_errors += 1
            continue

        text = path.read_text(encoding="utf-8")
        suffix = path.suffix.lower()
        if suffix == ".puml":
            errs = audit_usecase_puml_text(text, require_delimiters=True)
        elif suffix == ".md":
            errs = audit_usecase_md_text(text)
        else:
            errs = [f"Unsupported file extension '{suffix}' (expected .md or .puml)."]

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
