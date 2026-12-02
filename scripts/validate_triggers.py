#!/usr/bin/env python3
"""
Deterministic Level-1 Skill Trigger Disambiguation Evaluator.

Simulates agent startup discovery by indexing ONLY each skill's YAML frontmatter
(`name` + `description`) in skills/en/ and skills/vi/, then evaluates every prompt
in evals/trigger-evals.json via BM25 to verify zero cross-skill trigger collisions.

Usage:
  python3 scripts/validate_triggers.py
"""

from __future__ import annotations

import json
import math
import sys
from collections import Counter
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
ROOT = SCRIPT_DIR.parent
sys.path.insert(0, str(SCRIPT_DIR))

from search import tokenize  # noqa: E402
from validate_skills import parse_frontmatter  # noqa: E402


def build_frontmatter_index(lang: str) -> list[tuple[str, list[str]]]:
    docs: list[tuple[str, list[str]]] = []
    lang_dir = ROOT / "skills" / lang
    for sdir in sorted(p for p in lang_dir.iterdir() if p.is_dir()):
        fm, _ = parse_frontmatter((sdir / "SKILL.md").read_text(encoding="utf-8"))
        assert fm is not None
        name = str(fm.get("name", sdir.name))
        desc = str(fm.get("description", ""))
        tokens = tokenize(f"{name.replace('-', ' ')} {desc}")
        docs.append((name, tokens))
    return docs


def rank_skills(query: str, docs: list[tuple[str, list[str]]], k1: float = 1.5, b: float = 0.75) -> list[tuple[str, float]]:
    q_tokens = tokenize(query)
    n_docs = len(docs)
    avgdl = sum(len(toks) for _, toks in docs) / max(n_docs, 1)

    df: Counter[str] = Counter()
    for _, toks in docs:
        for t in set(toks):
            df[t] += 1

    scored: list[tuple[str, float]] = []
    for name, toks in docs:
        tf = Counter(toks)
        dl = len(toks)
        score = 0.0
        for qt in q_tokens:
            if qt not in tf:
                continue
            idf = math.log((n_docs - df[qt] + 0.5) / (df[qt] + 0.5) + 1.0)
            freq = tf[qt]
            score += idf * (freq * (k1 + 1.0)) / (freq + k1 * (1.0 - b + b * dl / max(avgdl, 1.0)))
        scored.append((name, score))

    scored.sort(key=lambda x: (-x[1], x[0]))
    return scored


def evaluate_triggers() -> tuple[int, int, list[str]]:
    eval_path = ROOT / "evals" / "trigger-evals.json"
    payload = json.loads(eval_path.read_text(encoding="utf-8"))
    cases = payload.get("cases", [])

    indices = {lang: build_frontmatter_index(lang) for lang in ("en", "vi", "zh", "ja") if (ROOT / "skills" / lang).is_dir()}
    errors: list[str] = []
    passed = 0

    for case in cases:
        cid = case["id"]
        lang = case["lang"]
        expected = case["expected_skill"]
        prompt = case["prompt"]
        ranked = rank_skills(prompt, indices[lang])
        top1, top1_score = ranked[0]
        top2, top2_score = ranked[1]
        if top1 == expected and top1_score > 0:
            passed += 1
        else:
            errors.append(
                f"{cid} [{lang}] expected '{expected}' but got '{top1}' ({top1_score:.2f}) vs #2 '{top2}' ({top2_score:.2f})"
            )

    return passed, len(cases), errors


def main() -> int:
    passed, total, errors = evaluate_triggers()
    if errors:
        for e in errors:
            print(f"[FAIL] {e}")
        print(f"\nTrigger eval accuracy: {passed}/{total} ({100.0 * passed / max(total, 1):.1f}%)")
        return 1

    print(f"[PASS] Trigger disambiguation evals: {passed}/{total} (100.0% top-1 accuracy across EN, VI, ZH & JA)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
