"""Compare settings on the golden set, the way you would before shipping.

    python evaluate.py            the comparison table
    python evaluate.py --failures the questions the last setting gets wrong
"""

import json
import sys
from pathlib import Path

from rag import NOT_FOUND, Retriever, answer, load_chunks

GOLDEN = Path(__file__).resolve().parent / "golden_set.json"
SETTINGS = [
    ("1. text only", dict(keep_heading=False, stem=False, min_score=0.0)),
    ("2. + headings in chunks", dict(keep_heading=True, stem=False, min_score=0.0)),
    ("3. + simple stemming", dict(keep_heading=True, stem=True, min_score=0.0)),
    ("4. + refuse weak matches", dict(keep_heading=True, stem=True, min_score=2.5)),
]


def evaluate(keep_heading, stem, min_score):
    """Return (metrics, failures) for one setting."""
    golden = json.loads(GOLDEN.read_text(encoding="utf-8"))
    retriever = Retriever(load_chunks(keep_heading=keep_heading), stem=stem)
    found = correct = refused = 0
    failures = []
    answerable = [g for g in golden if g["section"]]
    for item in golden:
        reply, results = answer(item["question"], retriever, min_score)
        if item["section"]:
            hit = item["section"] in [c["section"] for _, c in results]
            good = item["must_contain"] in reply
            found += hit
            correct += good
            if not good:
                failures.append((item["question"], "wrong section first" if hit else "not retrieved", reply))
        else:
            refused += reply == NOT_FOUND
            if reply != NOT_FOUND:
                failures.append((item["question"], "should have refused", reply))
    metrics = {
        "recall@3": found / len(answerable),
        "correct": correct / len(answerable),
        "refused when it should": refused / (len(golden) - len(answerable)),
    }
    return metrics, failures


def main():
    print(f"{'setting':28}{'recall@3':>10}{'correct':>10}{'refused when it should':>25}")
    for name, setting in SETTINGS:
        metrics, failures = evaluate(**setting)
        r, c, f = metrics.values()
        print(f"{name:28}{r:>10.0%}{c:>10.0%}{f:>25.0%}")
    if "--failures" in sys.argv:
        for question, reason, reply in failures:
            print(f"\n{question}\n  why: {reason}\n  got: {reply[:100]}")


if __name__ == "__main__":
    main()
