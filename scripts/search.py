#!/usr/bin/env python3
"""
Zero-dependency BM25 Offline Search Engine over the ITBA Knowledge Base (data/*.csv).

Supports Vietnamese diacritic-insensitive matching and bilingual EN/VI queries.

Usage:
  python3 scripts/search.py "ekyc banking" --domain domains --top 3
  python3 scripts/search.py "idempotency pii" --domain nfr --top 4
  python3 scripts/search.py "actor object" --domain all --top 5 --json
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import re
import sys
import unicodedata
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"

DOMAIN_FILES: dict[str, Path] = {
    "domains": DATA_DIR / "domains.csv",
    "nfr": DATA_DIR / "nfr-benchmarks.csv",
    "anti-patterns": DATA_DIR / "ba-anti-patterns.csv",
    "glossary": DATA_DIR / "glossary-itba.csv",
    "review": DATA_DIR / "review-checklist.csv",
    "tasks": DATA_DIR / "babok-tasks.csv",
    "techniques": DATA_DIR / "babok-techniques.csv",
    "competencies": DATA_DIR / "babok-competencies.csv",
    "perspectives": DATA_DIR / "babok-perspectives.csv",
}

LATIN_TOKEN_RE = re.compile(r"[a-z0-9]+")
CJK_RUN_RE = re.compile(r"[\u3040-\u30ff\u3400-\u4dbf\u4e00-\u9fff]+")


def normalize_text(text: str) -> str:
    """Lowercase and strip Vietnamese/Latin diacritics while preserving CJK (ZH/JA) characters."""
    text = text.replace("đ", "d").replace("Đ", "D")
    nfkd = unicodedata.normalize("NFKD", text)
    cleaned = "".join(ch for ch in nfkd if not unicodedata.combining(ch))
    return cleaned.lower()


def tokenize(text: str) -> list[str]:
    norm = normalize_text(text)
    tokens = LATIN_TOKEN_RE.findall(norm)
    for run in CJK_RUN_RE.findall(norm):
        if len(run) == 1:
            tokens.append(run)
        else:
            tokens.extend(run[i : i + 2] for i in range(len(run) - 1))
            tokens.extend(list(run))
    return tokens


def load_rows(domain: str) -> list[tuple[str, dict[str, str]]]:
    if domain == "all":
        targets = list(DOMAIN_FILES.items())
    elif domain in DOMAIN_FILES:
        targets = [(domain, DOMAIN_FILES[domain])]
    else:
        raise ValueError(f"Unknown domain '{domain}'. Choose from: {', '.join(DOMAIN_FILES)} or all.")

    rows: list[tuple[str, dict[str, str]]] = []
    for dom_name, csv_path in targets:
        if not csv_path.exists():
            continue
        with csv_path.open("r", encoding="utf-8", newline="") as fh:
            for row in csv.DictReader(fh):
                rows.append((dom_name, row))
    return rows


def bm25_search(
    query: str,
    domain: str = "all",
    top_k: int = 5,
    k1: float = 1.5,
    b: float = 0.75,
) -> list[dict]:
    query_tokens = tokenize(query)
    if not query_tokens:
        return []

    records = load_rows(domain)
    if not records:
        return []

    docs_tokens: list[list[str]] = []
    doc_freq: Counter[str] = Counter()

    for _, row in records:
        combined = " ".join(str(v) for v in row.values())
        toks = tokenize(combined)
        docs_tokens.append(toks)
        for t in set(toks):
            doc_freq[t] += 1

    n_docs = len(records)
    avgdl = sum(len(t) for t in docs_tokens) / max(n_docs, 1)

    scored: list[tuple[float, str, dict[str, str]]] = []
    for (dom_name, row), toks in zip(records, docs_tokens):
        tf = Counter(toks)
        dl = len(toks)
        score = 0.0
        for qt in query_tokens:
            if qt not in tf:
                continue
            df = doc_freq[qt]
            idf = math.log(1.0 + (n_docs - df + 0.5) / (df + 0.5))
            freq = tf[qt]
            denom = freq + k1 * (1.0 - b + b * (dl / max(avgdl, 1.0)))
            score += idf * ((freq * (k1 + 1.0)) / denom)
        if score > 0.0:
            scored.append((round(score, 4), dom_name, row))

    scored.sort(key=lambda x: x[0], reverse=True)
    return [
        {"score": s, "source": dom, "data": row}
        for s, dom, row in scored[:top_k]
    ]


def main() -> int:
    parser = argparse.ArgumentParser(description="BM25 search over ITBA CSV knowledge base.")
    parser.add_argument("query", help="Search keywords (EN or VI, diacritic-insensitive)")
    parser.add_argument(
        "--domain",
        default="all",
        choices=[*DOMAIN_FILES.keys(), "all"],
        help="Knowledge domain to search (default: all)",
    )
    parser.add_argument("--top", type=int, default=5, help="Max results to return (default: 5)")
    parser.add_argument("--json", action="store_true", dest="as_json", help="Emit JSON output")
    args = parser.parse_args()

    results = bm25_search(args.query, domain=args.domain, top_k=args.top)

    if args.as_json:
        print(json.dumps(results, ensure_ascii=False, indent=2))
        return 0

    if not results:
        print(f"No matches found for query: {args.query!r} (domain={args.domain})")
        return 0

    for idx, item in enumerate(results, start=1):
        row = item["data"]
        rid = row.get("id", "?")
        print(f"[{idx}] ({item['source']} | {rid} | score={item['score']})")
        for k, v in row.items():
            if k in ("id", "keywords"):
                continue
            print(f"    {k}: {v}")
        print()
    return 0


if __name__ == "__main__":
    sys.exit(main())
