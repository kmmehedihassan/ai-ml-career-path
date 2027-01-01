"""Run every >>> example in the lessons and theory pages and check that the output is right."""

import doctest
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
BLOCK = re.compile(r"^```python\n(.*?)^```", re.M | re.S)


def main():
    runner = doctest.DocTestRunner()
    pages = [*(ROOT / "lessons").glob("*.md"), *(ROOT / "theory").glob("*.md")]
    for page in sorted(pages):
        # Examples on one page share variables, as they would in a notebook.
        code = "\n".join(BLOCK.findall(page.read_text(encoding="utf-8")))
        runner.run(doctest.DocTestParser().get_doctest(code, {}, str(page.relative_to(ROOT)), page.name, 0))
    failed, tried = runner.summarize(verbose=False)[:2]
    print(f"{tried - failed} of {tried} lesson and theory examples are correct")
    sys.exit(bool(failed or not tried))


if __name__ == "__main__":
    main()
