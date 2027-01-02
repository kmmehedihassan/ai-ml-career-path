# Git and the terminal

> **In one line:** Git is a save button that remembers every save, and GitHub is where you share them.

**Level:** easy. **Time:** 90 minutes. **You need:** a computer with [Git](https://git-scm.com/downloads) and a free [GitHub](https://github.com/) account.

![Three places: your folder, the staging area, and the history. git add moves changes to staging, git commit saves them in the history, and git push copies the history to GitHub](../figures/git-places.svg)

## 1. The terminal in five commands

The terminal is a window where you type commands instead of clicking. In VS Code, open it with **Terminal → New Terminal**.

| Type | What happens |
| --- | --- |
| `pwd` | Shows which folder you are in |
| `ls` | Shows the files here |
| `cd projects` | Goes into the folder projects |
| `cd ..` | Goes one folder up |
| `mkdir game` | Makes a new folder |

Two tricks: **Tab** finishes a name for you, and the **up arrow** brings back your last command.

## 2. Tell Git who you are (once)

```bash
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
```

Use the same email as on GitHub, so that your work is counted as yours. This email is visible to everyone. GitHub can give you a private one under **Settings → Emails**.

## 3. Your first save

A save is called a **commit**. Go into your game folder and type:

```bash
git init                         # start remembering this folder
git status                       # what changed? Use this all the time
git add game.py                  # choose what goes into the next save
git commit -m "Add guessing game"
```

Why two steps, `add` and then `commit`? Think of packing a parcel. `add` puts things in the box, and `commit` closes it and writes the label. You decide what belongs together.

A good label finishes the sentence *"This commit will…"*: `Add score counter`, `Fix crash on empty input`. Not `changes` or `final2`.

## 4. Look back, and go back

```bash
git log --oneline                # all saves, newest first
git diff                         # what I changed since the last save
git restore game.py              # throw away my changes in this file
git revert 4f2a91c               # undo one old save, with a new save
```

**Careful with `git restore`:** changes that were never committed are gone for good.

## 5. Put it on GitHub

Make a new, empty repository on GitHub. Copy its address, and then:

```bash
git remote add origin https://github.com/YOU/guessing-game.git
git branch -M main
git push -u origin main
```

After the first time, `git push` is enough. `git pull` brings down what others changed.

**Never commit a password or an API key.** Deleting it later doesn't help, because the history remembers. Put secrets in a file called `.env`, and write `.env` in a file called `.gitignore`. If a key does slip out, cancel it on the website that gave it to you.

## 6. Branches: try without fear

![The main line with three commits. A branch leaves after the second, gets two commits of its own, and joins main again](../figures/git-branches.svg)

A **branch** is a side road. You change things there, and `main` keeps working.

```bash
git switch -c add-hints          # make a side road, and go there
# ... edit, add, commit ...
git switch main                  # back to the main road
git merge add-hints              # bring the work in
```

In a team you usually push the branch, and open a **pull request** on GitHub. Somebody reads it before it is merged.

## 7. A conflict is a question, not a disaster

Two branches changed the **same line**, and Git doesn't know which one you want. It marks the place:

```text
<<<<<<< HEAD
print("Guess a number from 1 to 100")
=======
print("Guess my secret number")
>>>>>>> add-hints
```

The top is your branch, and the bottom is the other one. Do three things:

1. Edit the file until it says what you want. Delete all three marker lines.
2. Run the program, to see that it still works.
3. `git add game.py`, then `git commit`.

## Make a conflict on purpose

Do this once in a test folder, and you will never fear it again:

1. Commit a file with one line.
2. `git switch -c a`, change that line, commit.
3. `git switch main`, change the same line differently, commit.
4. `git merge a`, and fix the conflict.

## When you are lost

| Problem | Do |
| --- | --- |
| "I don't know what state I'm in" | `git status`, and read it. It often tells you the next command |
| "I committed with a bad message" | `git commit --amend -m "Better"`, only before you push |
| "I want to stop this merge" | `git merge --abort` |
| "The push was rejected" | Someone pushed before you. `git pull`, then push again |

## Check yourself

1. What is the difference between `git add` and `git commit`?
2. Why work on a branch?
3. You pushed an API key by accident. What do you do first?

<details>
<summary>Answers</summary>

1. `add` chooses what goes into the next save. `commit` makes the save.
2. `main` keeps working while you try something, and others can read your change before it is merged.
3. Cancel the key, because you must assume that somebody has it. Cleaning the history comes second.

</details>

**Next:** [SQL: ask a database](11-sql.md)
