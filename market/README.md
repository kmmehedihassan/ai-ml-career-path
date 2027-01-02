# Counting the job market

These scripts made the numbers in [What the market asks for](../career/market.md). They need only Python.

```bash
python market/collect_jobs.py     # downloads open jobs from public company job boards
python market/count_jobs.py       # counts them, and writes market/results.json
python figures/make_figures.py market
```

| File | What it is |
| --- | --- |
| [`collect_jobs.py`](collect_jobs.py) | The list of companies, and the download |
| [`skills.json`](skills.json) | Which words count as which skill. The [CV tool](https://kmmehedihassan.github.io/ai-ml-career-path/cv) reads job posts with the same list |
| [`count_jobs.py`](count_jobs.py) | Which titles count, and the counting |
| [`results.json`](results.json) | The latest counts |

The job texts belong to the companies, so they stay on your computer and out of this repo.

**When you update the numbers,** read 20 titles and 20 matches with your own eyes first. The words in job posts change, and a pattern that was right last year can be wrong today. Then change the numbers in the text of `career/market.md` and `career/cv-works.md` as well.
