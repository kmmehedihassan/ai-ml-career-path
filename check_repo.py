"""Check links, interview questions and that starters match their solutions."""

import ast
import re
import sys
import unicodedata
from pathlib import Path

import quiz

ROOT = Path(__file__).resolve().parent
LINK = re.compile(r"\]\((?!https?:|mailto:)([^)\s]+)\)")


def anchors(path):
    """Return the heading anchors GitHub creates for a Markdown file."""
    found = set()
    for heading in re.findall(r"^#+ (.+)$", path.read_text(encoding="utf-8"), re.M):
        # Keep letters, marks and digits of any language. Bangla vowel signs are marks.
        kept = [c for c in heading.lower() if c in "-_ " or unicodedata.category(c)[0] in "LMN"]
        found.add("".join(kept).strip().replace(" ", "-"))
    return found


def outline(path):
    """Return the name, arguments and docstring of everything in an exercise."""
    tree = ast.parse(path.read_text(encoding="utf-8"))
    found = [ast.get_docstring(tree)]

    def walk(parent, prefix):
        for node in parent.body:
            if isinstance(node, ast.ClassDef):
                found.append((prefix + node.name, ast.get_docstring(node)))
                walk(node, node.name + ".")
            elif isinstance(node, ast.FunctionDef):
                found.append((prefix + node.name, ast.unparse(node.args), ast.get_docstring(node)))

    walk(tree, "")
    return found


def check_plan():
    """Every step says what, how and when it is done, and each week adds up to ten hours."""
    errors, hours = [], {}
    digits = str.maketrans("০১২৩৪৫৬৭৮৯", "0123456789")
    for page in [*sorted((ROOT / "roadmap").glob("phase-*.md")), ROOT / "roadmap/bn/phase-1-foundations.md"]:
        bangla = page.parent.name == "bn"
        how, done = ("**কীভাবে:**", "**শেষ হবে যখন:**") if bangla else ("**How:**", "**Done when:**")
        for week in re.split(r"^## (?=Week|সপ্তাহ)", page.read_text(encoding="utf-8"), flags=re.M)[1:]:
            number = int(re.match(r"\S+ (\d+)", week)[1].translate(digits))
            times = [int(h.translate(digits)) for h in re.findall(r"^- \[ \] \*\*\S+, (\d+) (?:h|ঘণ্টা):\*\* ", week, re.M)]
            steps = week.count("\n- [ ] ")
            if not (len(times) == steps == week.count(f"\n  - {how}") == week.count(f"\n  - {done}")):
                errors.append(f"{page.name}: week {number} has an incomplete step")
            if sum(times) != 10:
                errors.append(f"{page.name}: week {number} adds up to {sum(times)} hours")
            if hours.setdefault(number, times) != times:
                errors.append(f"week {number}: the Bangla plan has other hours")
    return errors


def main():
    errors = []
    pages = [p for p in ROOT.rglob("*.md") if not any(
        part in (".venv", ".pytest_cache", "node_modules", "site") for part in p.parts)]
    for page in pages:
        # Code such as rows[0](x) only looks like a link.
        text = re.sub(r"^```.*?^```", "", page.read_text(encoding="utf-8"), flags=re.M | re.S)
        for link in LINK.findall(text):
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

    for role in quiz.ROLES:
        try:
            if len(quiz.load(role)) != 12:
                errors.append(f"{role}: expected 12 practice questions")
        except KeyError as question:
            errors.append(f"{role}: no such question {question}")

    for topic in quiz.PAGE_TOPICS:
        for page in sorted((ROOT / topic).glob("[0-9]*.md")):
            questions, answers = quiz.load_page(page)
            if not questions or len(questions) != len(answers):
                errors.append(f"{page.name}: {len(questions)} questions, {len(answers)} answers")

    errors += check_plan()

    solutions = sorted((ROOT / "exercises" / "solutions").glob("ex*.py"))
    for solution in solutions:
        starter = ROOT / "exercises" / "starter" / solution.name
        if not starter.exists() or outline(starter) != outline(solution):
            errors.append(f"{solution.name}: starter and solution do not match")

    print("\n".join(errors) or f"OK: {len(pages)} pages and {len(solutions)} exercises checked")
    sys.exit(bool(errors))


if __name__ == "__main__":
    main()
