# Contributing

Beginners are welcome. If something confused you, that is a bug in the guide, so please open an issue.

- **Fixing a fact:** include a source.
- **Adding a resource:** it must be free, and it must be better than one already listed. The list stays short.
- **Adding a question:** use the same `### Question` and `<details>` format, so `quiz.py` can read it.
- **Adding to a lesson or theory page:** write code as `>>>` examples with their output, so `check_lessons.py` can test them.
- **Changing an exercise:** update `starter/`, `solutions/` and the test together.

- **Changing a figure:** edit `figures/make_figures.py` and run it. Don't edit the SVG files.

Before you open a pull request:

```bash
EX_TARGET=solutions pytest exercises -q
pip install -r examples/requirements.txt && pytest examples -q
python check_lessons.py
python check_repo.py
```

The website is built from these same Markdown files. To preview it: `cd site && npm ci && npm run dev`.

Translations are very welcome, starting with [Bangla](README.bn.md).

Write simply. Many readers use English as a second language.
