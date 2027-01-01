# Phase 1: Foundations, step by step

**English** | [বাংলা](bn/phase-1-foundations.md)

**Weeks 1 to 8.** At the end you can write Python, use Git and SQL, answer a question with data and build a small API.

Tick the steps as you go. Times add up to about 10 hours a week. Everything here is free.

## Week 1: Your first programs

**The idea:** a program is a list of instructions, run from top to bottom.

- [ ] **1 h:** Install Python and an editor with [your first seven days](first-week.md), day 1
- [ ] **3 h:** Watch [CS50P](https://cs50.harvard.edu/python/) weeks 0 and 1, pausing to type every example
- [ ] **2 h:** Watch week 2, on loops
- [ ] **3 h:** Build the number-guessing game without a tutorial
- [ ] **1 h:** Explain in writing what a variable, an `if` and a loop do

**Move on when:** you can write a loop without looking it up.

**If it is too hard:** do only weeks 0 and 1 of CS50P. Loops can wait until next week.

## Week 2: When things go wrong

**The idea:** errors are messages, and tests are promises.

- [ ] **3 h:** CS50P weeks 3 to 5: exceptions, libraries and tests
- [ ] **1 h:** Break your guessing game on purpose, five different ways. Read each error
- [ ] **4 h:** Do [exercise 01](../exercises/README.md), one function at a time
- [ ] **1 h:** Write one more test of your own for it
- [ ] **1 h:** Explain why tests exist to someone who doesn't code

**Move on when:** `pytest exercises/tests/test_ex01.py` is green.

## Week 3: Files

**The idea:** programs become useful when they read and write real files.

- [ ] **3 h:** CS50P weeks 6 and 7: files and regular expressions
- [ ] **5 h:** Write a script that sorts a messy folder by file type. Test it on a **copy**
- [ ] **1 h:** Read a CSV file and save it as JSON
- [ ] **1 h:** Write down which parts you had to look up twice

**Move on when:** you can read and write CSV and JSON.

## Week 4: Your own types

**The idea:** a class keeps data and the actions on it together.

- [ ] **2 h:** CS50P week 8: classes
- [ ] **6 h:** Build a command-line expense tracker: add, list, total by category, save to a file
- [ ] **1 h:** Rewrite your ugliest function with better names
- [ ] **1 h:** Explain `self` in three sentences

**Move on when:** you can explain `self`.

**Feeling slow?** This is the first dip. Open your week 1 code. You would write it better now.

## Week 5: Git and the terminal

**The idea:** Git is a save button with a memory.

- [ ] **3 h:** Do the "Main" levels of [Learn Git Branching](https://learngitbranching.js.org/)
- [ ] **2 h:** Put weeks 1 to 4 on GitHub, one repository each
- [ ] **2 h:** Make a branch, change a file, merge it
- [ ] **2 h:** Create a conflict on purpose, and fix it
- [ ] **1 h:** Write a README for your expense tracker using [the template](../templates/project-readme.md)

**Move on when:** you can branch, merge and fix a conflict.

## Week 6: SQL

**The idea:** you describe the table you want, and the database finds it.

- [ ] **4 h:** [SQLBolt](https://sqlbolt.com/), lessons 1 to 12
- [ ] **1 h:** Read about window functions in the [Python and SQL questions](../interview/01-python-sql.md)
- [ ] **4 h:** Do [exercise 02](../exercises/README.md)
- [ ] **1 h:** Draw a LEFT JOIN and an INNER JOIN on paper

**Move on when:** you can explain the difference between them.

## Week 7: NumPy and pandas

**The idea:** work on whole columns at once, not row by row. Then use them to answer one real question.

- [ ] **3 h:** The pandas course on [Kaggle Learn](https://www.kaggle.com/learn)
- [ ] **1 h:** Read sections 1 to 3 of [lesson 1](../lessons/01-maths-you-need.md)
- [ ] **5 h:** Do [project 1](projects.md#project-1-answer-a-question-with-data)
- [ ] **1 h:** Show it to a friend. Write down the first question they ask

**Move on when:** you answered one question with data, and know what shape `X @ w` has.

## Week 8: Just enough maths, and your first API

**The idea:** a slope tells you which way to go. An API lets other people use what you made.

- [ ] **2 h:** Finish [lesson 1](../lessons/01-maths-you-need.md)
- [ ] **1 h:** Watch the first three videos of [3Blue1Brown's linear algebra](https://www.3blue1brown.com/topics/linear-algebra)
- [ ] **2 h:** Work through [lesson 13](../lessons/13-python-for-backends.md), and run the [first API example](../examples/first_api/README.md)
- [ ] **4 h:** Put your week 4 expense tracker behind an API of your own, with five tests
- [ ] **1 h:** Explain a slope, and then an API, to a friend

**Move on when:** bad input to your API returns a clear error, and you can explain a slope.

**Why an API so early, with no model?** Because most AI engineering is a good backend with a model inside. This is also your first project that strangers can use.

**Too much for one week?** Take two. The API is worth it.

**You can now:** write real scripts, share code, query a database, answer a question with data and build a small API. That is already useful at work.

**Next:** [Phase 2: machine learning](phase-2-machine-learning.md)
