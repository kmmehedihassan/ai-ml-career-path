"""Check that internal links work and every interview question can be read."""

import re
import sys
from pathlib import Path

import quiz

ROOT = Path(__file__).resolve().parent
LINK = re.compile(r"\]\((?!https?:|mailto:)([^)\s]+)\)")


def anchors(path):
    """Return the heading anchors GitHub creates for a Markdown file."""
    found = set()
    for heading in re.findall(r"^#+ (.+)$", path.read_text(encoding="utf-8"), re.M):
        found.add(re.sub(r"[^\w\- ]", "", heading.lower()).strip().replace(" ", "-"))
    return found


def main():
    errors = []
    pages = [p for p in ROOT.rglob("*.md") if ".venv" not in p.parts]
    for page in pages:
        for link in LINK.findall(page.read_text(encoding="utf-8")):
            name, _, anchor = link.partition("#")
            target = (page.parent / name).resolve() if name else page
            where = page.relative_to(ROOT)
            if not target.exists():
                errors.append(f"{where}: missing file {link}")
            elif anchor and anchor not in anchors(target):
                errors.append(f"{where}: missing heading {link}")

    for topic, filename in quiz.TOPICS.items():
        text = (quiz.FOLDER / filename).read_text(encoding="utf-8")
        headings, cards = len(re.findall(r"^### ", text, re.M)), len(quiz.load(topic))
        if headings != cards:
            errors.append(f"{filename}: {headings} questions but {cards} readable")

    print("\n".join(errors) or f"OK: {len(pages)} pages checked")
    sys.exit(bool(errors))


if __name__ == "__main__":
    main()
