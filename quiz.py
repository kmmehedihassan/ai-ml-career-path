"""Practise the interview questions in your terminal. No installs needed.

    python quiz.py                     5 random questions
    python quiz.py --topic llm -n 10   10 questions on one topic
    python quiz.py --list              topics and question counts
"""

import argparse
import random
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
FOLDER = ROOT / "interview"
TOPICS = {
    "python": "01-python-sql.md",
    "ml": "02-machine-learning.md",
    "dl": "03-deep-learning.md",
    "llm": "04-llm-rag-agents.md",
    "mlops": "05-mlops.md",
    "stats": "08-statistics.md",
    "scenarios": "09-scenarios.md",
}
# These topics come from the "Check yourself" part of each page.
PAGE_TOPICS = ("lessons", "theory")
CHECK = re.compile(
    r"^## Check yourself\n(?P<q>.*?)<details>\s*<summary>Answers</summary>(?P<a>.*?)</details>",
    re.M | re.S,
)
NUMBERED = re.compile(r"^\d+\. (.+)$", re.M)
CARD = re.compile(
    r"^### (?P<q>.+?)\n+<details>\s*<summary>.*?</summary>\n(?P<a>.*?)</details>",
    re.M | re.S,
)


def load_page(path):
    """Return (questions, answers) from a page's "Check yourself" part."""
    found = CHECK.search(path.read_text(encoding="utf-8"))
    if not found:
        return [], []
    return NUMBERED.findall(found["q"]), NUMBERED.findall(found["a"])


def load(topic):
    """Return a list of (question, answer) pairs for one topic."""
    if topic in PAGE_TOPICS:
        cards = []
        for path in sorted((ROOT / topic).glob("[0-9]*.md")):
            title = path.read_text(encoding="utf-8").partition("\n")[0].lstrip("# ")
            cards += [(f"({title}) {q}", a) for q, a in zip(*load_page(path))]
        return cards
    text = (FOLDER / TOPICS[topic]).read_text(encoding="utf-8")
    return [(m["q"].strip(), m["a"].strip()) for m in CARD.finditer(text)]


def main():
    parser = argparse.ArgumentParser(description="Interview question practice")
    topics = [*TOPICS, *PAGE_TOPICS]
    parser.add_argument("--topic", choices=topics, help="default: all topics")
    parser.add_argument("-n", type=int, default=5, help="number of questions")
    parser.add_argument("--list", action="store_true", help="show topics")
    args = parser.parse_args()

    if args.list:
        for topic in topics:
            print(f"{topic:10} {len(load(topic))} questions")
        return

    cards = [c for t in ([args.topic] if args.topic else topics) for c in load(t)]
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
