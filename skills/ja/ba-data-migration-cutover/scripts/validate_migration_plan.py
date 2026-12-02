#!/usr/bin/env python3
"""
Deterministic Validator for BA Data Migration & Go-Live Cutover Specifications.

Verifies that a Data Migration & Cutover Markdown document (EN or VI) contains:
1. Migration Scope (active vs. archive / strategy).
2. Source-to-Target Data Mapping Specification (DMS) table (`MAP-xx` or Source/Target columns).
3. Data Cleansing / Null-Default / Quarantine rules (`CLN-xx` or Cleansing section).
4. Pre/Post-ETL Reconciliation checkpoints covering BOTH:
   - Row Count completeness (`COUNT`, `row count`, `số dòng`, `số lượng bản ghi`)
   - Financial / Control Sum (`SUM`, `balance`, `0.00`, `tổng tiền`, `số dư`)
5. Explicit Data Freeze window (`Data Freeze`, `Đóng băng dữ liệu`, `READ ONLY`).
6. Explicit Go / No-Go gate & Point of No Return (`Go/No-Go`, `Go / No-Go`, `Point of No Return`, `Điểm không thể quay lui`).
7. Explicit Rollback / Backout plan (`Rollback`, `Backout`, `Kế hoạch quay lui`, `Hoàn tác`).

Exit codes:
  0 = PASS
  1 = FAIL
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

SCOPE_RE = re.compile(
    r"^#{1,3}\s+.*(?:migration scope|scope|phạm vi chuyển đổi|phạm vi migration|chiến lược chuyển đổi|迁移范围|数据迁移范围|移行範囲|データ移行範囲|移行方針)",
    re.IGNORECASE | re.MULTILINE,
)
MAPPING_HEADING_RE = re.compile(
    r"^#{1,3}\s+.*(?:source-to-target|data mapping|\bDMS\b|ánh xạ dữ liệu|bảng mapping|数据映射|映射规范|データマッピング|マッピング仕様)",
    re.IGNORECASE | re.MULTILINE,
)
MAP_ID_OR_TABLE_RE = re.compile(
    r"(?:\bMAP-\d+\b|\|\s*[^|]*source[^|]*\|\s*[^|]*target[^|]*\||\|\s*[^|]*nguồn[^|]*\|\s*[^|]*đích[^|]*\||\|\s*[^|]*源[^|]*\|\s*[^|]*目标[^|]*\||\|\s*[^|]*移行元[^|]*\|\s*[^|]*移行先[^|]*\|)",
    re.IGNORECASE,
)
CLEANSING_RE = re.compile(
    r"(?:\bCLN-\d+\b|cleansing|quarantine|dirty[- ]data|làm sạch dữ liệu|cách ly dữ liệu|giá trị mặc định|数据清洗|隔离区|脏数据|データクレンジング|隔離|デフォルト値)",
    re.IGNORECASE,
)
RECON_COUNT_RE = re.compile(
    r"(?:\bCOUNT\s*\(|row\s+count|record\s+count|số\s+dòng|số\s+lượng\s+bản\s+ghi|行数|记录数|件数|レコード数)",
    re.IGNORECASE,
)
RECON_SUM_RE = re.compile(
    r"(?:\bSUM\s*\(|control\s+total|financial\s+sum|ledger_balance|\b0\.00\b|tổng\s+số\s+dư|tổng\s+tiền|总金额|余额汇总|合計金額|残高合計)",
    re.IGNORECASE,
)
DATA_FREEZE_RE = re.compile(
    r"(?:data\s+freeze|freeze\s+window|đóng\s+băng\s+dữ\s+liệu|ngừng\s+ghi|khóa\s+ghi|数据冻结|停止写入|データ凍結|更新停止)",
    re.IGNORECASE,
)
GONOGO_RE = re.compile(
    r"(?:go\s*/\s*no-?go|point\s+of\s+no\s+return|\bPoNR\b|điểm\s+không\s+thể\s+quay\s+lui|不可回退点|放行决策|移行判定|引き返し不能点)",
    re.IGNORECASE,
)
ROLLBACK_HEADING_RE = re.compile(
    r"^#{1,3}\s+.*(?:rollback|backout|quay lui|hoàn tác|回滚|回退|切り戻し|ロールバック)",
    re.IGNORECASE | re.MULTILINE,
)
ROLLBACK_STEPS_RE = re.compile(
    r"(?:\bRBK-\d+\b|rollback\s+trigger|backout|kích\s+hoạt\s+rollback|kích\s+hoạt\s+quay\s+lui|bước\s+quay\s+lui|触发回滚|回滚步骤|切り戻し条件|切り戻し手順)",
    re.IGNORECASE,
)


def validate_migration_doc(path: Path) -> tuple[list[str], dict]:
    if not path.is_file():
        return [f"File not found: {path}"], {}

    text = path.read_text(encoding="utf-8")
    errors: list[str] = []

    if not SCOPE_RE.search(text):
        errors.append("Missing 'Migration Scope' / 'Phạm vi chuyển đổi dữ liệu' section.")

    if not (MAPPING_HEADING_RE.search(text) and MAP_ID_OR_TABLE_RE.search(text)):
        errors.append(
            "Missing Source-to-Target Data Mapping Specification (DMS) section/table ('MAP-xx' or Source/Target columns)."
        )

    if not CLEANSING_RE.search(text):
        errors.append(
            "Missing Data Cleansing / Null-Default / Quarantine rules ('CLN-xx' or Cleansing section)."
        )

    has_count = bool(RECON_COUNT_RE.search(text))
    has_sum = bool(RECON_SUM_RE.search(text))
    if not has_count or not has_sum:
        missing_parts = []
        if not has_count:
            missing_parts.append("Row Count ('COUNT')")
        if not has_sum:
            missing_parts.append("Financial/Control Sum ('SUM' / '0.00')")
        errors.append(
            f"Incomplete Pre/Post-ETL Reconciliation strategy; missing: {', '.join(missing_parts)}."
        )

    if not DATA_FREEZE_RE.search(text):
        errors.append("Missing explicit 'Data Freeze' / 'Đóng băng dữ liệu' window in Cutover plan.")

    if not GONOGO_RE.search(text):
        errors.append("Missing 'Go / No-Go' decision gate or 'Point of No Return' checkpoint.")

    if not (ROLLBACK_HEADING_RE.search(text) or ROLLBACK_STEPS_RE.search(text)):
        errors.append("Missing explicit 'Rollback Plan' / 'Kế hoạch quay lui' section and triggers.")

    stats = {
        "map_rules": len(set(re.findall(r"\bMAP-\d+\b", text))),
        "cln_rules": len(set(re.findall(r"\bCLN-\d+\b", text))),
        "rec_gates": len(set(re.findall(r"\bREC-\d+\b", text))),
        "cut_steps": len(set(re.findall(r"\bCUT-\d+\b", text))),
        "rbk_steps": len(set(re.findall(r"\bRBK-\d+\b", text))),
    }
    return errors, stats


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Validate a BA Data Migration DMS, Reconciliation & Cutover Runbook Markdown file."
    )
    parser.add_argument("path", help="Path to the Data Migration & Cutover Markdown (.md) file")
    args = parser.parse_args()

    errors, stats = validate_migration_doc(Path(args.path))
    if stats:
        print(
            f"Scanned '{args.path}' | MAP={stats['map_rules']} | CLN={stats['cln_rules']} | "
            f"REC={stats['rec_gates']} | CUT={stats['cut_steps']} | RBK={stats['rbk_steps']}"
        )

    if errors:
        for err in errors:
            print(f"[FAIL] {err}")
        return 1

    print("[PASS] Data Migration & Cutover Runbook validation passed with 0 errors.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
