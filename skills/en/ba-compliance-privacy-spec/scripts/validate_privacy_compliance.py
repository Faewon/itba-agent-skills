#!/usr/bin/env python3
"""Deterministic multilingual validator for Privacy, DPIA & Regulatory Compliance Specs."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

TBC_RE = re.compile(r"\[(?:TO BE CONFIRMED|CẦN XÁC NHẬN|待确认|要確認)\]", re.IGNORECASE)


def validate_privacy_compliance(path: Path, allow_tbc: bool = False) -> list[str]:
    text = path.read_text(encoding="utf-8")
    errors: list[str] = []

    if not re.search(r"\bPII-\d+\b", text):
        errors.append("Missing PII data inventory IDs (PII-xx).")

    if not re.search(r"(gdpr|pdpa|decree\s*13|nghị định 13|appi|pipl|pci.?dss|iso\s*27001|個人情報保護法|个人信息保护法)", text, re.IGNORECASE):
        errors.append("Missing applicable regulatory framework (GDPR / PDPA / Decree 13 / APPI / PIPL / PCI-DSS).")

    if not re.search(r"(lawful basis|consent|cơ sở pháp lý|đồng ý|合法性基础|同意|法的根拠|同意)", text, re.IGNORECASE):
        errors.append("Missing Lawful Basis & Consent Matrix section.")

    if not re.search(r"(retention|erasure|dsar|anonymiz|lưu trữ|xóa dữ liệu|ẩn danh|保留期限|删除权|匿名化|保存期間|削除権|匿名化)", text, re.IGNORECASE):
        errors.append("Missing Data Retention & Right-to-Erasure / DSAR SLA section.")

    if not re.search(r"(dpia|impact assessment|đánh giá tác động|影响评估|影響評価)", text, re.IGNORECASE):
        errors.append("Missing DPIA (Data Protection Impact Assessment) risk & mitigation section.")

    if not re.search(r"(cross.?border|encryption|aes-256|tls\s*1\.3|chuyển dữ liệu xuyên biên giới|mã hóa|跨境|加密|越境|暗号化)", text, re.IGNORECASE):
        errors.append("Missing Cross-Border Transfer & Encryption controls.")

    if not allow_tbc and TBC_RE.search(text):
        errors.append("Unresolved TBC confirmation markers remain (pass --allow-tbc for drafts).")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate a Privacy, DPIA & Regulatory Compliance Specification.")
    parser.add_argument("file", help="Path to privacy compliance Markdown file")
    parser.add_argument("--allow-tbc", action="store_true", help="Allow TBC markers in draft mode")
    args = parser.parse_args()

    p = Path(args.file)
    if not p.exists():
        print(f"[FAIL] File not found: {p}")
        return 1

    errs = validate_privacy_compliance(p, allow_tbc=args.allow_tbc)
    if errs:
        print(f"[FAIL] {p} failed Privacy & Compliance validation:")
        for e in errs:
            print(f"  - {e}")
        return 1

    print(f"[PASS] {p} — Privacy & Compliance validation passed with 0 errors.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
