# Your first seven days

**English** | [বাংলা](bn/first-week.md)

The hardest part is starting. This plan needs about an hour and a half a day and ends with your own code on GitHub.

| Day | Do | Finished when |
| --- | --- | --- |
| **1** | Read [your first program](../basics/01-your-first-program.md), and run its examples in the page | Both "Your turn" tasks are solved |
| **2** | Install [Python](https://www.python.org/downloads/) and [VS Code](https://code.visualstudio.com/). Write a file that greets you by name | You ran a file you wrote |
| **3** | Read [decisions](../basics/02-decisions.md) | A script says whether a number is even |
| **4** | Read [loops](../basics/03-loops.md) | A script prints a times table |
| **5** | Build a number-guessing game without a tutorial | You can play it and win |
| **6** | Create a GitHub account. Follow parts 1 to 5 of [Git and the terminal](../basics/10-git.md). Push your game | Your game has a public link |
| **7** | Rest. Then write five lines: what you learned, and what confused you | It is in your [progress file](../PROGRESS.md) |

**Like videos better?** [CS50P](https://cs50.harvard.edu/python/) weeks 0 to 2, from Harvard, cover the same days. It is free, and optional.

**Can't install anything today?** Skip day 2, and write your code in the [sandbox](https://kmmehedihassan.github.io/ai-ml-career-path/sandbox) on this site. It runs Python in your browser, even on a phone. Start with [say hello](https://kmmehedihassan.github.io/ai-ml-career-path/sandbox#example=hello) on day 2 and [a times table](https://kmmehedihassan.github.io/ai-ml-career-path/sandbox#example=table) on day 4. Still install Python this week if you can, because day 6 needs files on a computer.

## The number-guessing game

Try it alone for an hour first, from an empty file or from [this half-finished version](https://kmmehedihassan.github.io/ai-ml-career-path/sandbox#example=guess). Then, if you need them, open the hints one at a time.

<details>
<summary>Hint 1</summary>

`random.randint(1, 100)` picks the secret number. You need `import random` first.

</details>

<details>
<summary>Hint 2</summary>

`input()` always gives you text. Turn it into a number with `int()`.

</details>

<details>
<summary>Hint 3</summary>

Use `while True:` and leave the loop with `break` when the guess is right.

</details>

**Make it better:** count the guesses, handle someone typing "banana", and let the player choose the range.

## Things everyone feels in week one

- **"I keep forgetting the syntax."** So do professionals. Looking things up is part of the job.
- **"The error message is scary."** Read the last line first. It usually says what went wrong, and the line above says where.
- **"I'm too slow."** Nobody will ever ask how long week one took.
- **"I'm too old, or not a maths person."** You need patience much more than talent. Do day 1.

Next: [week 2 of the roadmap](README.md#phase-1-foundations-weeks-18).
