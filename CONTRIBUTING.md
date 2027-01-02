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

## Tasks inside a lesson

In the [basics](basics/README.md), a part called `### Your turn: ...` becomes an editor on the website. Write it in this order: the task, the starting code, `It should print:` with the goal in a `text` block, and one answer inside `<details><summary>Show one answer</summary>`.

`node site/check_sandbox.mjs` runs the answer and compares it with the goal. It also makes sure that the starting code isn't right already.

## Steps in the roadmap

Each step needs four things: a kind with its hours (`**Learn, 2 h:**`), what to do, a `**How:**` line and a `**Done when:**` line. A week adds up to 10 hours, and the Bangla plan has the same hours. `python check_repo.py` checks this.
