#!/usr/bin/env python3
"""Deterministic multilingual validator for Event-Driven Architecture & Async Messaging Specs."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

TBC_RE = re.compile(r"\[(?:TO BE CONFIRMED|CẦN XÁC NHẬN|待确认|要確認)\]", re.IGNORECASE)


def validate_event_spec(path: Path, allow_tbc: bool = False) -> list[str]:
    text = path.read_text(encoding="utf-8")
    errors: list[str] = []

    if not re.search(r"\bDE-\d+\b", text):
        errors.append("Missing Domain Event IDs (DE-xx).")

    if not re.search(r"(producer|consumer|topic|broker|kafka|rabbitmq|pubsub|nhà sản xuất|người tiêu thụ|生产者|消费者|プロデューサー|コンシューマー)", text, re.IGNORECASE):
        errors.append("Missing Producer / Consumer / Topic mapping.")

    if not re.search(r"(partition.?key|ordering|khóa phân vùng|分区键|パーティションキー)", text, re.IGNORECASE):
        errors.append("Missing Partition Key / message ordering specification.")

    if not re.search(r"(event_id|schema_version|occurred_at|asyncapi|json schema)", text, re.IGNORECASE):
        errors.append("Missing versioned event envelope fields (event_id / occurred_at / schema_version).")

    if not re.search(r"(outbox|idempoten|at-least-once|dedup|lũy đẳng|幂等|べき等|冪等)", text, re.IGNORECASE):
        errors.append("Missing Transactional Outbox / Delivery Guarantee / Consumer Idempotency.")

    if not re.search(r"(dlq|dead.?letter|retry|backoff|replay|hàng đợi thư chết|死信队列|デッドレター)", text, re.IGNORECASE):
        errors.append("Missing Retry Backoff & Dead-Letter Queue (DLQ) replay policy.")

    if not re.search(r"(eventual consistency|pending|async ux|nhất quán cuối cùng|最终一致性|結果整合性)", text, re.IGNORECASE):
        errors.append("Missing Eventual Consistency UX handling specification.")

    if not allow_tbc and TBC_RE.search(text):
        errors.append("Unresolved TBC confirmation markers remain (pass --allow-tbc for drafts).")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate an Event-Driven Architecture / Async Messaging Specification.")
    parser.add_argument("file", help="Path to event architecture spec Markdown file")
    parser.add_argument("--allow-tbc", action="store_true", help="Allow TBC markers in draft mode")
    args = parser.parse_args()

    p = Path(args.file)
    if not p.exists():
        print(f"[FAIL] File not found: {p}")
        return 1

    errs = validate_event_spec(p, allow_tbc=args.allow_tbc)
    if errs:
        print(f"[FAIL] {p} failed Event Architecture Spec validation:")
        for e in errs:
            print(f"  - {e}")
        return 1

    print(f"[PASS] {p} — Event Architecture validation passed with 0 errors.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
