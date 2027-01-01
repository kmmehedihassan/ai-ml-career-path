"""Practise the interview questions in your terminal. No installs needed.

    python quiz.py                     5 random questions
    python quiz.py --topic llm -n 10   10 questions on one topic
    python quiz.py --list              topics and question counts
"""

import argparse
import random
import re
from pathlib import Path

FOLDER = Path(__file__).resolve().parent / "interview"
TOPICS = {
    "python": "01-python-sql.md",
    "ml": "02-machine-learning.md",
    "dl": "03-deep-learning.md",
    "llm": "04-llm-rag-agents.md",
    "mlops": "05-mlops.md",
    "stats": "08-statistics.md",
    "scenarios": "09-scenarios.md",
}
CARD = re.compile(
    r"^### (?P<q>.+?)\n+<details>\s*<summary>.*?</summary>\n(?P<a>.*?)</details>",
    re.M | re.S,
)


def load(topic):
    """Return a list of (question, answer) pairs for one topic."""
    text = (FOLDER / TOPICS[topic]).read_text(encoding="utf-8")
    return [(m["q"].strip(), m["a"].strip()) for m in CARD.finditer(text)]


def main():
    parser = argparse.ArgumentParser(description="Interview question practice")
    parser.add_argument("--topic", choices=TOPICS, help="default: all topics")
    parser.add_argument("-n", type=int, default=5, help="number of questions")
    parser.add_argument("--list", action="store_true", help="show topics")
    args = parser.parse_args()

    if args.list:
        for topic in TOPICS:
            print(f"{topic:10} {len(load(topic))} questions")
        return

    cards = [c for t in ([args.topic] if args.topic else TOPICS) for c in load(t)]
    cards = random.sample(cards, min(max(args.n, 1), len(cards)))
    missed = []
    try:
        for i, (question, answer) in enumerate(cards, start=1):
            print(f"\n[{i}/{len(cards)}] {question}")
            input("Answer out loud, then press Enter... ")
            print(f"\n{answer}\n")
            if input("Did you get it? [y/n] ").strip().lower() != "y":
                missed.append(question)
    except (EOFError, KeyboardInterrupt):
        print("\nStopped early.")
        return
    print(f"\nYou got {len(cards) - len(missed)} of {len(cards)}.")
    if missed:
        print("Review these tomorrow:")
        for question in missed:
            print(f"  - {question}")


if __name__ == "__main__":
    main()
