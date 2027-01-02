# AI/ML career path

**English** | [বাংলা](README.bn.md)

**Read it on the website:** [kmmehedihassan.github.io/ai-ml-career-path](https://kmmehedihassan.github.io/ai-ml-career-path/), where you see one step at a time, run the code in the page and get your tasks checked. The [Today page](https://kmmehedihassan.github.io/ai-ml-career-path/today) gives you three small things a day, and a mango tree that grows when you practise.

A free path from "I can use a computer" to "I can pass an AI or ML engineering interview". It has a 36-week roadmap with clear steps, 22 lessons on the basics, 20 deeper lessons, 18 simple theory pages, 20 auto-graded coding exercises, 6 runnable example projects, a career guide and 130 interview questions with answers.

Everything you need is here, so you don't need another course, a GPU or a maths degree to start. You do need about 10 hours a week and the patience to get stuck often.

## Start here

**Lost? Read [Start here](START-HERE.md).** It tells you where to begin, how to study a week and what to ignore.

![Skill rises steadily over 36 weeks, while confidence goes up and down](figures/learning-curve.svg)

| You are | Go to |
| --- | --- |
| New to programming | [Your first seven days](roadmap/first-week.md) |
| Able to write Python, new to ML | [Week 7, step by step](roadmap/phase-1-foundations.md#week-7-numpy-and-pandas) |
| Already a developer | [12-week fast track](roadmap/fast-track.md) |
| Unsure which job to aim for | [Which role fits you](career/roles.md) |
| Ready to apply | [Make your CV stronger](https://kmmehedihassan.github.io/ai-ml-career-path/cv), then [getting hired](career/getting-hired.md) |
| Facing an interview soon | Short prep: [AI engineer](interview/ai-engineer-prep.md) or [ML engineer](interview/ml-engineer-prep.md) |

## What's inside

| Folder | What it gives you |
| --- | --- |
| [`roadmap/`](roadmap/README.md) | The plan with daily steps for all 36 weeks, [project briefs](roadmap/projects.md), [free resources](roadmap/resources.md) and [study habits](roadmap/study-habits.md) |
| [`basics/`](basics/README.md) | Python, Git, SQL, pandas, scikit-learn, PyTorch, APIs, Docker and a web page **from zero**, with tasks that check themselves |
| [`lessons/`](lessons/README.md) | Gradient descent, attention, RAG and more, worked by hand with small numbers |
| [`career/`](career/roles.md) | Roles explained, [what 332 open AI engineer jobs ask for](career/market.md), [eight works for your CV](career/cv-works.md), and how to get a first job |
| [CV tool](https://kmmehedihassan.github.io/ai-ml-career-path/cv) | Finds your next three works, repairs your CV lines, and compares you with a job post |
| [`theory/`](theory/README.md) | The ideas behind ML and AI in plain words: one everyday picture and one worked example each |
| [Watch how AI works](https://kmmehedihassan.github.io/ai-ml-career-path/watch) | Ten short animations: RAG, agents, MCP, context, batching and more |
| [Guess the output](https://kmmehedihassan.github.io/ai-ml-career-path/predict) | 34 small puzzles. Guess what the code prints, then watch it run line by line |
| [Mock interview](https://kmmehedihassan.github.io/ai-ml-career-path/mock) | Hear a question, answer out loud against the clock, and listen to yourself |
| [Offline](https://kmmehedihassan.github.io/ai-ml-career-path/offline) | Save the whole website on your phone, with Python, and learn without internet |
| [Sandbox](https://kmmehedihassan.github.io/ai-ml-career-path/sandbox) | Write and run any Python or SQL in your browser. Every code block in the lessons opens there with one click |
| [`exercises/`](exercises/README.md) | 20 exercises with tests that mark your work. [Do them in your browser](https://kmmehedihassan.github.io/ai-ml-career-path/exercises/), or on your computer |
| [`examples/`](examples/README.md) | A first API, an honest ML project, a RAG system with evaluation, a model API, an MCP server and a chat page |
| [`interview/`](interview/README.md) | Questions with hidden answers, five system designs, a [mock interview kit](interview/11-mock-interviews.md) and behavioural prep |
| [`login/`](login/README.md) | How accounts work, the rules that protect them, and how to set them up |
| [`market/`](market/README.md) | The scripts that count the open jobs, so you can repeat it |
| [`templates/`](templates/README.md) | CV, project README, design page and trackers |
| [`reference/`](reference/README.md) | A plain-language glossary and a one-page cheat sheet |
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
   python quiz.py --topic theory
   python quiz.py --topic starter   # new to programming? begin here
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
