# Starter questions

Easy ones for your first weeks. Say the answer out loud, even if it feels silly.

### What is a program?

<details>
<summary>Answer</summary>

A list of instructions that a computer follows from top to bottom, like a recipe. It does exactly what you wrote, and not what you meant.

</details>

### What is a variable?

<details>
<summary>Answer</summary>

A name for a value, like a label on a jar. After `tea = 15`, you can write `tea` wherever you mean 15. Put something new in the jar and the label stays.

</details>

### What does an `if` do?

<details>
<summary>Answer</summary>

It asks a yes or no question, and runs the lines under it only when the answer is yes.

```python
rain = True
if rain:
    print("Take an umbrella")
```

</details>

### What is a loop, and when do you need one?

<details>
<summary>Answer</summary>

It repeats some lines. Use one when you would otherwise copy and paste. `for` goes through a collection, one item at a time. `while` repeats as long as something is true.

</details>

### What is a function?

<details>
<summary>Answer</summary>

A named piece of work you can use again and again. You give it inputs (**arguments**) and it gives something back (**return**). Like a tea machine: water and leaves in, tea out.

</details>

### What is the difference between `print` and `return`?

<details>
<summary>Answer</summary>

`print` shows something to a **person**. `return` gives something back to the **program**, so that other code can use it. A function that only prints can't be used in a sum.

</details>

### Why does `"2" + "3"` give `"23"`?

<details>
<summary>Answer</summary>

Because of the quotes. They are pieces of text, and adding text sticks it together. Turn them into numbers first: `int("2") + int("3")` is 5.

</details>

### What is the first item in a Python list: `items[0]` or `items[1]`?

<details>
<summary>Answer</summary>

`items[0]`. Python counts from zero. The last item is `items[-1]`. Everybody gets this wrong sometimes.

</details>

### Your program shows a long red error. What do you read first?

<details>
<summary>Answer</summary>

The **last line**. It names the problem, such as `NameError: name 'tae' is not defined`. Then look just above it for the line number in your file.

</details>

### What is a bug, and how do you hunt one?

<details>
<summary>Answer</summary>

The program does something you didn't want. Find the smallest example that still goes wrong, then print the values along the way until one surprises you. The bug is just before that.

</details>

### What is a library?

<details>
<summary>Answer</summary>

Code that other people wrote, which you can use with `import`. You don't build a bicycle each time you go to the shop.

</details>

### What is a test?

<details>
<summary>Answer</summary>

A small program that checks another program: "with this input, I expect that answer". It lets you change code without fear, because you find out at once if something broke.

</details>

### What is Git, in one sentence?

<details>
<summary>Answer</summary>

A save button with a memory: it keeps every version you save, so you can look back, go back and work with others.

</details>

### What is a database, and what is SQL?

<details>
<summary>Answer</summary>

A database keeps data in tables, like very strict spreadsheets. SQL is the language for asking it questions: `SELECT name FROM students WHERE age > 18`.

</details>

### What does it mean for a computer to learn?

<details>
<summary>Answer</summary>

You show it many examples, and it adjusts its own numbers until its guesses become good. Nobody writes the rule. It is found in the examples.

</details>
