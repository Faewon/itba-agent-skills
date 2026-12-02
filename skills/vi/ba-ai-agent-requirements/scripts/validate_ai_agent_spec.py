#!/usr/bin/env python3
"""Deterministic multilingual validator for AI / LLM & Agentic System Requirements Specs."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

TBC_RE = re.compile(r"\[(?:TO BE CONFIRMED|CẦN XÁC NHẬN|待确认|要確認)\]", re.IGNORECASE)


def validate_ai_agent_spec(path: Path, allow_tbc: bool = False) -> list[str]:
    text = path.read_text(encoding="utf-8")
    errors: list[str] = []

    if not re.search(r"\bAI-\d+\b", text):
        errors.append("Missing AI requirement IDs (AI-xx).")

    if not re.search(r"(golden|eval|evaluation|benchmark|đánh giá|bộ kiểm thử|评测|评估集|評価データ|ベンチマーク)", text, re.IGNORECASE):
        errors.append("Missing Golden Evaluation Dataset / Eval Rubric section.")

    if not re.search(r"(hallucination|faithfulness|accuracy|ảo giác|độ chính xác|幻觉|准确率|ハルシネーション|精度)", text, re.IGNORECASE):
        errors.append("Missing quantified accuracy / hallucination / faithfulness metrics.")

    if not re.search(r"(latency|p95|token|cost|độ trễ|chi phí|延迟|成本|レイテンシ|トークン|コスト)", text, re.IGNORECASE):
        errors.append("Missing latency (p95) and/or token cost budget SLOs.")

    if not re.search(r"(guardrail|prompt.?injection|refusal|rào chắn|từ chối|护栏|注入|拒绝|ガードレール|インジェクション|拒否)", text, re.IGNORECASE):
        errors.append("Missing Prompt-Injection & Refusal Guardrails section.")

    if not re.search(r"(hitl|human.in.the.loop|fallback|escalat|chuyển người|can thiệp|人工介入|兜底|エスカレーション|フォールバック)", text, re.IGNORECASE):
        errors.append("Missing Human-in-the-Loop (HITL) / Fallback escalation policy.")

    if not re.search(r"(pii|privacy|redact|mask|bảo mật|ẩn danh|隐私|脱敏|個人情報|マスキング)", text, re.IGNORECASE):
        errors.append("Missing PII redaction / data privacy boundary before model egress.")

    if not re.search(r"\d+(?:\.\d+)?\s*(%|ms|s|usd|\$|vnd|jpy|cny|tokens?)", text, re.IGNORECASE):
        errors.append("No quantified numeric SLO targets (%, ms/s, cost, or token limits) found.")

    if not allow_tbc and TBC_RE.search(text):
        errors.append("Unresolved TBC confirmation markers remain (pass --allow-tbc for drafts).")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate an AI / LLM / Agentic Requirements Specification.")
    parser.add_argument("file", help="Path to AI agent spec Markdown file")
    parser.add_argument("--allow-tbc", action="store_true", help="Allow TBC markers in draft mode")
    args = parser.parse_args()

    p = Path(args.file)
    if not p.exists():
        print(f"[FAIL] File not found: {p}")
        return 1

    errs = validate_ai_agent_spec(p, allow_tbc=args.allow_tbc)
    if errs:
        print(f"[FAIL] {p} failed AI Agent Spec validation:")
        for e in errs:
            print(f"  - {e}")
        return 1

    print(f"[PASS] {p} — AI Agent Requirements validation passed with 0 errors.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
