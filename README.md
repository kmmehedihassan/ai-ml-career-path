# AI/ML career path

A free path from "I can use a computer" to "I can pass an AI or ML engineering interview". It has a 36-week roadmap, a career guide, six portfolio projects, 12 auto-graded coding exercises and an interview question bank with answers.

You don't need a paid course, a GPU or a maths degree to start. You do need about 10 hours a week and the patience to get stuck often.

## Start here

| You are | Go to |
| --- | --- |
| New to programming | [Roadmap, week 1](roadmap/README.md) |
| Able to write Python, new to ML | [Roadmap, week 7](roadmap/README.md#phase-1-foundations-weeks-18) |
| Unsure which job to aim for | [Which role fits you](career/roles.md) |
| Ready to apply | [Getting hired](career/getting-hired.md) |
| Facing an interview soon | [Interview plan](interview/README.md) |

## What's inside

| Folder | What it gives you |
| --- | --- |
| [`roadmap/`](roadmap/README.md) | The week-by-week plan, [project briefs](roadmap/projects.md) and [checked free resources](roadmap/resources.md) |
| [`career/`](career/roles.md) | Roles explained, how careers grow, and how to get a first job |
| [`exercises/`](exercises/README.md) | 12 exercises, from text chunking to an agent loop, with tests that mark your work |
| [`interview/`](interview/README.md) | Questions with hidden answers, system design walkthroughs and behavioural prep |
| [`PROGRESS.md`](PROGRESS.md) | A checklist to tick off in your own fork |

## How to use it

1. **Fork** this repo (the button at the top right of the page), then clone your fork.
2. Set it up:

   ```bash
   git clone https://github.com/YOUR_USERNAME/ai-ml-career-path.git
   cd ai-ml-career-path
   python -m venv .venv
   source .venv/bin/activate        # Windows: .venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. Open [`exercises/starter/ex01_text_tools.py`](exercises/starter/ex01_text_tools.py), replace the `raise NotImplementedError` lines, and mark your work:

   ```bash
   pytest exercises/tests/test_ex01.py
   ```

4. Practise interview questions in the terminal:

   ```bash
   python quiz.py                   # 5 random questions
   python quiz.py --topic llm -n 10
   ```

5. Commit as you go. By week 36, your fork is also evidence that you finished something hard.

## The path at a glance

```mermaid
flowchart LR
    A["Weeks 1–8<br/>Python, Git, SQL, maths"] --> B["Weeks 9–16<br/>Machine learning"]
    B --> C["Weeks 17–20<br/>Deep learning"]
    C --> D["Weeks 21–26<br/>LLMs, RAG, agents"]
    D --> E["Weeks 27–30<br/>Ship it: APIs, Docker, CI"]
    E --> F["Weeks 31–36<br/>Capstone and interviews"]
```

## Three rules that save months

1. **Build before you feel ready.** After each lesson, close it and rebuild the idea yourself. If you can't, you watched it but didn't learn it.
2. **Finish fewer things.** One deployed project with a test set beats ten copied notebooks.
3. **Measure.** "It works well" is a feeling. "Recall@5 went from 0.61 to 0.78 on 50 questions" is engineering.

## Contributing

Found a mistake or a dead link? Please open an issue or a pull request. See [CONTRIBUTING.md](CONTRIBUTING.md).

Free to use, copy and adapt under the [MIT License](LICENSE).
