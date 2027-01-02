# Phase 1: Foundations, step by step

**English** | [বাংলা](bn/phase-1-foundations.md)

**Weeks 1 to 8.** At the end you can write Python, use Git and SQL, answer a question with data and build a small API.

Do the steps in order, from top to bottom. Each one says what to do, how to do it, and when it is done. Times add up to about 10 hours a week.

## Week 1: Your first programs

**The idea:** a program is a list of instructions, run from top to bottom.

- [ ] **Learn, 1 h:** [Your first program](../basics/01-your-first-program.md)
  - **How:** Press **Try it** under each example, run it, and change one thing. Type the two tasks yourself
  - **Done when:** both tasks are solved
- [ ] **Learn, 1 h:** [Decisions](../basics/02-decisions.md)
  - **How:** Before you run an example, guess what it prints
  - **Done when:** you can say what the colon and the four spaces do
- [ ] **Learn, 2 h:** [Loops](../basics/03-loops.md)
  - **How:** Press **Step through** on the example that adds up prices, and watch `total` change
  - **Done when:** all three tasks are solved without looking at the answer
- [ ] **Practise, 1 h:** [Guess the output](https://kmmehedihassan.github.io/ai-ml-career-path/predict), level "Warm up"
  - **How:** Run the code in your head first. If you are wrong, watch it run line by line
  - **Done when:** you got 4 of 5 right in one round
- [ ] **Build, 4 h:** [The number-guessing game](first-week.md#the-number-guessing-game)
  - **How:** Start in the sandbox. Then install Python and do it again in a file on your computer. Open a hint only after 30 minutes alone
  - **Done when:** a friend can play it and win
- [ ] **Explain, 1 h:** Write five lines: what do a variable, an `if` and a loop do?
  - **How:** Write for somebody who has never coded. Use no technical words
  - **Done when:** you never had to look anything up

**Move on when:** you can write a loop without looking it up.

**If it is too hard:** do only the first two lessons this week. Loops can wait until next week.

**Want a second teacher?** [CS50P](https://cs50.harvard.edu/python/) weeks 0 to 2 cover the same ground as videos. It is optional.

## Week 2: When things go wrong

**The idea:** errors are messages, and tests are promises.

- [ ] **Learn, 1 h:** [Functions](../basics/04-functions.md)
  - **How:** Go slowly through part 2, where `return` and `print` are compared. Everybody mixes them up at first
  - **Done when:** you can say why `a` is `None` in that example
- [ ] **Learn, 2 h:** [Lists and dictionaries](../basics/05-lists-and-dictionaries.md)
  - **How:** Type the counting pattern in part 4 three times from memory
  - **Done when:** all three tasks are solved
- [ ] **Learn, 1 h:** [Errors and tests](../basics/06-errors-and-tests.md)
  - **How:** Run the example that fails on purpose, and read the message from the bottom up
  - **Done when:** the palindrome tests pass
- [ ] **Practise, 1 h:** Break your guessing game in five different ways
  - **How:** Delete a colon, misspell a name, remove the `int()`, and so on. Read each error before you repair it
  - **Done when:** you can match five errors with their causes
- [ ] **Build, 4 h:** [Exercise 01](../exercises/README.md)
  - **How:** Write one function, run the tests, then write the next. Red is normal
  - **Done when:** every test is green
- [ ] **Explain, 1 h:** Why do tests exist? Tell somebody who doesn't code
  - **How:** Use an example from daily life, such as tasting the soup before the guests arrive
  - **Done when:** they can repeat it in their own words

**Move on when:** you can read an error and say which line to look at.

**Want a second teacher?** [CS50P](https://cs50.harvard.edu/python/) weeks 3 to 5. Optional.

## Week 3: Files

**The idea:** programs become useful when they read and write real files.

- [ ] **Learn, 2 h:** [Files](../basics/07-files.md)
  - **How:** Run each example. Then open one in the sandbox and read a different column
  - **Done when:** both tasks are solved
- [ ] **Learn, 1 h:** [Text patterns](../basics/08-text-patterns.md)
  - **How:** Keep the table of pieces open while you solve the tasks. Nobody knows it by heart
  - **Done when:** you can read `01\d{9}` aloud as a sentence
- [ ] **Build, 5 h:** A script that sorts a messy folder by file type
  - **How:** Make a folder with 20 files of different kinds. First **print** where each file would go. Only then move them. Work on a **copy**
  - **Done when:** it runs twice in a row without an error
- [ ] **Practise, 1 h:** Read a CSV file and save it as JSON
  - **How:** Take a real one, such as your bank statement or a cricket table. Turn the numbers into numbers
  - **Done when:** `json.load` can read your file again
- [ ] **Explain, 1 h:** Make your own page of things you looked up twice
  - **How:** One line and one small example for each
  - **Done when:** the page has at least five lines

**Move on when:** you can read and write CSV and JSON.

**Want a second teacher?** [CS50P](https://cs50.harvard.edu/python/) weeks 6 and 7. Optional.

## Week 4: Your own types

**The idea:** a class keeps data and the actions on it together.

- [ ] **Learn, 2 h:** [Classes](../basics/09-classes.md)
  - **How:** Press **Step through** in part 2, and watch which object changes
  - **Done when:** the small expense tracker at the end works
- [ ] **Build, 6 h:** A command-line expense tracker
  - **How:** Four parts, one per day: add an expense, list them, total by category, save to a file. Start from your answer to the last task
  - **Done when:** you close it, open it again, and your expenses are still there
- [ ] **Practise, 1 h:** Rewrite your ugliest function
  - **How:** Better names first. Then cut it in two if it does two things
  - **Done when:** you understand it without a comment
- [ ] **Explain, 1 h:** What is `self`? Three sentences
  - **How:** Use `asha.withdraw(100)` as your example
  - **Done when:** your sentences contain the words "before the dot"

**Move on when:** you can explain `self`.

**Feeling slow?** This is the first dip. Open your week 1 code. You would write it better now.

**Want a second teacher?** [CS50P](https://cs50.harvard.edu/python/) week 8. Optional.

## Week 5: Git and the terminal

**The idea:** Git is a save button with a memory.

- [ ] **Learn, 2 h:** [Git and the terminal](../basics/10-git.md)
  - **How:** Keep a terminal open beside the lesson, and type every command in a test folder
  - **Done when:** `git log --oneline` shows three saves of your own
- [ ] **Practise, 2 h:** Put weeks 1 to 4 on GitHub
  - **How:** One repository for each project. Write messages that finish the sentence "This commit will..."
  - **Done when:** you can open your game's page on your phone
- [ ] **Practise, 2 h:** Make a branch, change a file, and merge it
  - **How:** Do it once in the terminal. Then do it again as a pull request on GitHub
  - **Done when:** `main` has the change
- [ ] **Practise, 2 h:** Create a conflict on purpose, and fix it
  - **How:** Follow "Make a conflict on purpose" at the end of the lesson. Do it twice
  - **Done when:** the second time takes less than five minutes
- [ ] **Build, 1 h:** A README for your expense tracker
  - **How:** Fill in [the template](../templates/project-readme.md): what it does, how to run it, one picture
  - **Done when:** a friend can run it with only the README
- [ ] **Explain, 1 h:** Draw the four places: folder, staging, history, GitHub
  - **How:** On paper, from memory. Write the command on each arrow
  - **Done when:** it matches the picture in the lesson

**Move on when:** you can branch, merge and fix a conflict.

**Want a game?** [Learn Git Branching](https://learngitbranching.js.org/) lets you move branches around with your own hands. Optional, and fun.

## Week 6: SQL

**The idea:** you describe the table you want, and the database finds it.

- [ ] **Learn, 2 h:** [SQL: ask a database](../basics/11-sql.md)
  - **How:** Run each query, then change the `WHERE`. Guess the number of rows before you run it
  - **Done when:** both tasks are solved
- [ ] **Learn, 2 h:** [SQL: joins and windows](../basics/12-sql-joins.md)
  - **How:** One part at a time. Take a break before windows
  - **Done when:** all three tasks are solved
- [ ] **Build, 4 h:** [Exercise 02](../exercises/README.md)
  - **How:** Write the query in the sandbox first, where you can see the tables. Then put it in the exercise
  - **Done when:** every test is green
- [ ] **Practise, 1 h:** The SQL part of the [Python and SQL questions](../interview/01-python-sql.md)
  - **How:** Answer out loud, and only then open the answer
  - **Done when:** you have marked the ones you missed, to see them again
- [ ] **Explain, 1 h:** Draw a LEFT JOIN and an INNER JOIN
  - **How:** Two small tables on paper, with lines between equal numbers
  - **Done when:** your drawing shows where a NULL comes from

**Move on when:** you can explain the difference between the two joins.

**Want a second teacher?** [SQLBolt](https://sqlbolt.com/) has short interactive lessons. Optional.

## Week 7: NumPy and pandas

**The idea:** work on whole columns at once, not row by row. Then use them to answer one real question.

- [ ] **Learn, 1 h:** [NumPy](../basics/13-numpy.md)
  - **How:** For each example, say the shape before you run it
  - **Done when:** you can say what `axis=0` squeezes
- [ ] **Learn, 2 h:** [pandas](../basics/14-pandas.md)
  - **How:** Run each part, then ask the same table a question of your own
  - **Done when:** both tasks are solved
- [ ] **Learn, 1 h:** Parts 1 to 3 of [the maths you need](../lessons/01-maths-you-need.md)
  - **How:** Do the sums on paper. The numbers are small
  - **Done when:** you know what shape `X @ w` has
- [ ] **Build, 5 h:** [Project 1: answer a question with data](projects.md#project-1-answer-a-question-with-data)
  - **How:** Choose the question first, then the data. Follow the five steps at the end of the pandas lesson
  - **Done when:** you have one chart, and two sentences that answer the question
- [ ] **Explain, 1 h:** Show it to a friend
  - **How:** Say nothing for the first minute, and watch where they look
  - **Done when:** you wrote down their first question

**Move on when:** you answered one question with data.

**Want a second teacher?** The pandas course on [Kaggle Learn](https://www.kaggle.com/learn). Optional.

## Week 8: Just enough maths, and your first API

**The idea:** a slope tells you which way to go. An API lets other people use what you made.

- [ ] **Learn, 2 h:** The rest of [the maths you need](../lessons/01-maths-you-need.md)
  - **How:** With a pencil. When a symbol scares you, put a number in its place
  - **Done when:** you can say what a slope of −3 tells you
- [ ] **Learn, 2 h:** [Python for backends](../lessons/13-python-for-backends.md)
  - **How:** Press **Try it** on the API example, then send it something wrong, such as an age of "banana"
  - **Done when:** you know what the number 422 means
- [ ] **Practise, 1 h:** Run the [first API example](../examples/first_api/README.md)
  - **How:** Start it on your computer, and open `/docs` in your browser
  - **Done when:** you added one expense by clicking in `/docs`
- [ ] **Build, 4 h:** Put your week 4 expense tracker behind an API of your own
  - **How:** One door at a time: first list, then add, then total. Write five tests, two of them with bad input
  - **Done when:** your five tests are green
- [ ] **Explain, 1 h:** Explain a slope, and then an API, to a friend
  - **How:** A hill for the slope. A tea stall's counter for the API
  - **Done when:** they ask a question you can answer

**Move on when:** bad input to your API returns a clear error, and you can explain a slope.

**Why an API so early, with no model?** Because most AI engineering is a good backend with a model inside. This is also your first project that strangers can use.

**Too much for one week?** Take two. The API is worth it.

**Want pictures that move?** [3Blue1Brown's linear algebra](https://www.3blue1brown.com/topics/linear-algebra), the first three videos. Optional, and beautiful.

**You can now:** write real scripts, share code, query a database, answer a question with data and build a small API. That is already useful at work.

**Next:** [Phase 2: machine learning](phase-2-machine-learning.md)
