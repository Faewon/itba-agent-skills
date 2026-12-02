#!/usr/bin/env python3
"""
Deterministic Validator for BA Change Request (CR-xx) & 6-Layer Impact Specifications.

Verifies that a Change Request Markdown document (EN or VI) includes:
1. Traceable CR identifier ('CR-01', ...).
2. As-Specified (Before) vs. Proposed (After) comparison ('Before'/'As-Specified' & 'After'/'Proposed', or 'Trước'/'Hiện tại' & 'Sau'/'Đề xuất').
3. Coverage across all 6 Impact Layers:
   - Layer 1: Business / Compliance Rules ('Business', 'Compliance', 'BR-', 'Nghiệp vụ', 'Tuân thủ')
   - Layer 2: Scope / BRD / SRS ('Scope', 'BRD', 'SRS', 'FR-', 'Phạm vi')
   - Layer 3: UI / Screen / RBAC ('UI', 'Screen', 'SCR-', 'RBAC', 'Giao diện', 'Màn hình', 'Phân quyền')
   - Layer 4: Database / ERD / Migration ('Database', 'ERD', 'DB', 'Migration', 'CSDL', 'Dữ liệu')
   - Layer 5: API / Integration / Partner ('API', 'Integration', 'Partner', 'Webhook', 'Tích hợp', 'Đối tác')
   - Layer 6: QA / UAT / Effort / Timeline ('UAT', 'QA', 'TC-', 'Effort', 'Timeline', 'Kiểm thử', 'Tiến độ', 'Nguồn lực')
4. Affected Artifact Version Bump list ('v1.', 'version', 'phiên bản').
5. Explicit CCB Disposition ('Approve', 'Defer', 'Reject' or 'Phê duyệt', 'Hoãn', 'Từ chối').

Usage:
  python3 scripts/validate_cr_impact.py cr-01.md
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

CR_ID_RE = re.compile(r"\bCR-\d+\b")
BEFORE_RE = re.compile(
    r"(?:as-specified|before|current\s+baseline|trước\s+thay\s+đổi|hiện\s+tại|đã\s+chốt|变更前|当前基线|変更前|現行仕様|現行ベースライン)",
    re.IGNORECASE,
)
AFTER_RE = re.compile(
    r"(?:proposed|after|target\s+change|sau\s+thay\s+đổi|đề\s+xuất|变更后|拟定变更|変更後|変更案|提案)",
    re.IGNORECASE,
)

LAYER_CHECKS: list[tuple[str, re.Pattern[str]]] = [
    (
        "Layer 1 (Business & Compliance Rules)",
        re.compile(r"(?:business\s*&\s*compliance|business\s+rule|\bBR-\d+\b|luật\s+nghiệp\s+vụ|tuân\s+thủ|业务规则|合规|業務ルール|コンプライアンス)", re.IGNORECASE),
    ),
    (
        "Layer 2 (Scope & BRD/SRS)",
        re.compile(r"(?:\bBRD\b|\bSRS\b|\bFR-\d+\b|scope|phạm\s+vi|范围|範囲|要件定義)", re.IGNORECASE),
    ),
    (
        "Layer 3 (UI Screens & RBAC)",
        re.compile(r"(?:\bUI\b|screen|\bSCR-\d+\b|\bRBAC\b|giao\s+diện|màn\s+hình|phân\s+quyền|界面|画面|权限|権限)", re.IGNORECASE),
    ),
    (
        "Layer 4 (Database ERD & Data Migration)",
        re.compile(r"(?:database|\bERD\b|\bCSDL\b|cơ\s+sở\s+dữ\s+liệu|migration|backfill|数据库|迁移|データベース|移行)", re.IGNORECASE),
    ),
    (
        "Layer 5 (API & External Partners)",
        re.compile(r"(?:\bAPI\b|partner|webhook|integration|tích\s+hợp|đối\s+tác|接口|集成|合作伙伴|連携|外部連携)", re.IGNORECASE),
    ),
    (
        "Layer 6 (QA/UAT Regression, Effort & Timeline)",
        re.compile(r"(?:\bUAT\b|regression|\bTC-\d+\b|effort|timeline|person-day|man-day|kiểm\s+thử|tiến\s+độ|nỗ\s+lực|验收测试|回归|工作量|进度|受入テスト|回帰|工数|スケジュール)", re.IGNORECASE),
    ),
]

VERSION_BUMP_RE = re.compile(r"(?:v\d+\.\d+\s*(?:->|→)\s*v\d+\.\d+|version\s+bump|nâng\s+phiên\s+bản|cập\s+nhật\s+phiên\s+bản|版本升级|版本更新|バージョン更新|版数更新)", re.IGNORECASE)
CCB_DECISION_RE = re.compile(
    r"(?:\bapprove\b|\bdefer\b|\breject\b|phê\s+duyệt|hoãn|lùi\s+sang|từ\s+chối|批准|审批通过|延期|延后|驳回|拒绝|承認|保留|却下)",
    re.IGNORECASE,
)


def validate_cr_doc(path: Path) -> tuple[dict, list[str]]:
    if not path.is_file():
        return {}, [f"File not found: {path}"]

    text = path.read_text(encoding="utf-8")
    errors: list[str] = []

    cr_ids = sorted(set(CR_ID_RE.findall(text)))
    if not cr_ids:
        errors.append("Missing Change Request identifier ('CR-01', ...).")

    if not (BEFORE_RE.search(text) and AFTER_RE.search(text)):
        errors.append("Missing 'As-Specified (Before)' vs. 'Proposed (After)' baseline comparison.")

    layers_found = 0
    for label, pattern in LAYER_CHECKS:
        if pattern.search(text):
            layers_found += 1
        else:
            errors.append(f"Missing impact evaluation for {label}.")

    if not VERSION_BUMP_RE.search(text):
        errors.append("Missing Affected Artifact Version Bump manifest (e.g., 'v1.0 -> v1.1').")

    if not CCB_DECISION_RE.search(text):
        errors.append("Missing Change Control Board (CCB) disposition ('Approve / Defer / Reject').")

    summary = {"cr_ids": cr_ids, "layers_covered": layers_found}
    return summary, errors


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Validate a BA Change Request (CR-xx) & 6-Layer Impact Assessment Markdown file."
    )
    parser.add_argument("path", help="Path to the Change Request Markdown (.md) file")
    args = parser.parse_args()

    summary, errors = validate_cr_doc(Path(args.path))
    if summary:
        print(
            f"Scanned '{args.path}' | CR IDs={','.join(summary['cr_ids']) or 'None'} | "
            f"Impact Layers={summary['layers_covered']}/6"
        )
    if errors:
        for err in errors:
            print(f"[FAIL] {err}")
        return 1

    print("[PASS] Change Request & 6-Layer Impact validation passed with 0 errors.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
