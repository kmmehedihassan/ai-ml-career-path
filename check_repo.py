"""Check links, interview questions and that starters match their solutions."""

import ast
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


def main():
    errors = []
    pages = [p for p in ROOT.rglob("*.md") if not any(
        part in (".venv", ".pytest_cache", "node_modules", "site") for part in p.parts)]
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

    for topic in quiz.PAGE_TOPICS:
        for page in sorted((ROOT / topic).glob("[0-9]*.md")):
            questions, answers = quiz.load_page(page)
            if not questions or len(questions) != len(answers):
                errors.append(f"{page.name}: {len(questions)} questions, {len(answers)} answers")

    solutions = sorted((ROOT / "exercises" / "solutions").glob("ex*.py"))
    for solution in solutions:
        starter = ROOT / "exercises" / "starter" / solution.name
        if not starter.exists() or outline(starter) != outline(solution):
            errors.append(f"{solution.name}: starter and solution do not match")

    print("\n".join(errors) or f"OK: {len(pages)} pages and {len(solutions)} exercises checked")
    sys.exit(bool(errors))


if __name__ == "__main__":
    main()
