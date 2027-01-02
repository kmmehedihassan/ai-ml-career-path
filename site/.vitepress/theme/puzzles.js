// "Guess the output". The first option is the right one; the page mixes them.
// check_sandbox.mjs runs every program and compares it with the first option.
// 'error' means that the program stops with an error, 'nothing' that it prints nothing.
export const LEVELS = [['easy', 'Warm up'], ['tricky', 'Tricky'], ['data', 'Data and ML']]
export const PUZZLES = [
  // ---- Warm up ----
  { id: 'copy-number', level: 'easy', code: `a = 3
b = a
a = 10
print(b)`, options: ['3', '10', '13', 'error'], why: '`b = a` gives b the value that a has **at that moment**. Changing a later doesn’t touch b.' },
  { id: 'text-times', level: 'easy', code: `print("2" * 3)`, options: ['222', '6', '2 2 2', 'error'], why: 'The quotes make it text. Text times 3 means the text repeated three times.' },
  { id: 'two-divisions', level: 'easy', code: `print(7 // 2, 7 % 2)`, options: ['3 1', '3.5 1', '4 1', '3 0.5'], why: '`//` keeps only the whole part, and `%` is what is left over. 7 = 2 × 3 + 1.' },
  { id: 'range-sum', level: 'easy', code: `total = 0
for i in range(1, 4):
    total += i
print(total)`, options: ['6', '10', '4', '3'], why: '`range(1, 4)` is 1, 2, 3. The last number is never included.' },
  { id: 'index', level: 'easy', code: `word = "python"
print(word[1])`, options: ['y', 'p', 'n', 'error'], why: 'Counting starts at 0, so `word[0]` is p and `word[1]` is y.' },
  { id: 'elif-order', level: 'easy', code: `mark = 85
if mark >= 50:
    print("pass")
elif mark >= 80:
    print("great")`, options: ['pass', 'great', 'pass\ngreat', 'nothing'], why: 'Python takes the **first** branch that is true and skips the rest. Put the strictest check first.' },
  { id: 'no-return', level: 'easy', code: `def add(a, b):
    total = a + b

print(add(2, 3))`, options: ['None', '5', 'total', 'error'], why: 'The function works out 5 but never hands it back. Without `return`, a function gives None.' },
  { id: 'text-plus', level: 'easy', code: `print("5" + "5")`, options: ['55', '10', '5 5', 'error'], why: 'Plus glues two texts together. `input()` also gives text, which is why this bug is so common.' },
  { id: 'after-loop', level: 'easy', code: `for i in range(3):
    pass
print(i)`, options: ['2', '3', '0', 'error'], why: 'The name i keeps its last value after the loop, and the last value of `range(3)` is 2.' },
  { id: 'append-list', level: 'easy', code: `nums = [1, 2, 3]
nums.append([4, 5])
print(len(nums))`, options: ['4', '5', '3', 'error'], why: '`append` adds **one** thing, here a whole list. Use `extend` to add its items one by one.' },
  { id: 'split', level: 'easy', code: `text = "tea and toast"
print(len(text.split()))`, options: ['3', '13', '2', '11'], why: '`split()` cuts the text at spaces into a list of 3 words, and `len` counts the words.' },
  { id: 'break', level: 'easy', code: `for n in [1, 2, 3, 4]:
    if n == 3:
        break
    print(n)`, options: ['1\n2', '1\n2\n3', '1\n2\n4', '4'], why: '`break` leaves the loop at once. To skip only the 3 and go on, use `continue`.' },

  // ---- Tricky ----
  { id: 'same-list', level: 'tricky', code: `a = [1, 2]
b = a
b.append(3)
print(a)`, options: ['[1, 2, 3]', '[1, 2]', '[3]', 'error'], why: 'Both names point to **the same list**. Use `b = a.copy()` when you want a second one.' },
  { id: 'default-list', level: 'tricky', code: `def add(item, box=[]):
    box.append(item)
    return box

first = add(1)
print(add(2))`, options: ['[1, 2]', '[2]', '[1]', 'error'], why: 'The default list is made **once**, when the function is defined, and then shared. Use `box=None` and create the list inside.' },
  { id: 'sort-none', level: 'tricky', code: `nums = [3, 1, 2]
ordered = nums.sort()
print(ordered)`, options: ['None', '[1, 2, 3]', '[3, 1, 2]', 'error'], why: '`nums.sort()` changes the list itself and returns None. `sorted(nums)` gives you a new list.' },
  { id: 'slice', level: 'tricky', code: `print("machine"[1:4])`, options: ['ach', 'mach', 'achi', 'mac'], why: 'Start at position 1, and stop **before** position 4. That is 4 − 1 = 3 letters.' },
  { id: 'float', level: 'tricky', code: `print(0.1 + 0.2 == 0.3)`, options: ['False', 'True', '0.3', 'error'], why: 'Computers store decimals in binary, so the sum is 0.30000000000000004. Compare with `math.isclose`.' },
  { id: 'upper', level: 'tricky', code: `def shout(word):
    word.upper()
    return word

print(shout("cat"))`, options: ['cat', 'CAT', 'None', 'error'], why: 'Text never changes. `upper()` makes a **new** text, and nobody kept it. Write `word = word.upper()`.' },
  { id: 'scope', level: 'tricky', code: `x = 1

def change():
    x = 2

change()
print(x)`, options: ['1', '2', 'None', 'error'], why: 'The x inside the function is a different x, and it disappears when the function ends.' },
  { id: 'or', level: 'tricky', code: `name = ""
print(name or "friend")`, options: ['friend', 'True', 'False', 'nothing'], why: '`or` gives the first value that counts as true. Empty text, 0 and empty lists count as false.' },
  { id: 'zip', level: 'tricky', code: `print(len(list(zip([1, 2, 3], ["a", "b"]))))`, options: ['2', '3', '5', 'error'], why: '`zip` stops at the shorter list and **says nothing**. With data, use `strict=True` to catch it.' },
  { id: 'remove-loop', level: 'tricky', code: `nums = [1, 2, 2, 3]
for n in nums:
    if n == 2:
        nums.remove(n)
print(nums)`, options: ['[1, 2, 3]', '[1, 3]', '[1, 2, 2, 3]', 'error'], why: 'After one 2 is removed, the list slides left and the loop steps over the next 2. Build a new list instead.' },
  { id: 'int-text', level: 'tricky', code: `print(int("3.5"))`, options: ['error', '3', '4', '3.5'], why: '`int()` reads only whole numbers from text. `int(float("3.5"))` works and gives 3.' },
  { id: 'finally', level: 'tricky', code: `def check():
    try:
        return "answer"
    finally:
        print("clean up")

print(check())`, options: ['clean up\nanswer', 'answer\nclean up', 'answer', 'clean up'], why: '`finally` always runs, even when the function is already on its way out with a return value.' },
  { id: 'closure', level: 'tricky', code: `jobs = [lambda: i for i in range(3)]
print([job() for job in jobs])`, options: ['[2, 2, 2]', '[0, 1, 2]', '[0, 0, 0]', 'error'], why: 'Each function looks up i **when it is called**. By then the loop has ended and i is 2. Write `lambda i=i: i`.' },
  { id: 'generator', level: 'tricky', code: `nums = (n for n in [1, 2, 3])
print(sum(nums), sum(nums))`, options: ['6 0', '6 6', '0 6', 'error'], why: 'A generator can be read only once. The second sum finds nothing left.' },

  // ---- Data and ML ----
  { id: 'numpy-times', level: 'data', code: `import numpy as np
print([1, 2] * 2, np.array([1, 2]) * 2)`, options: ['[1, 2, 1, 2] [2 4]', '[2, 4] [2 4]', '[1, 2, 1, 2] [1 2 1 2]', 'error'], why: 'A list repeats itself. A numpy array does the sum on every item.' },
  { id: 'axis', level: 'data', code: `import numpy as np
table = np.array([[1, 2],
                  [3, 4]])
print(table.mean(axis=0))`, options: ['[2. 3.]', '[1.5 3.5]', '2.5', '[4. 6.]'], why: '`axis=0` squeezes the rows together, so you get one mean for each **column**: (1+3)/2 and (2+4)/2.' },
  { id: 'accuracy', level: 'data', code: `truth = [0] * 95 + [1] * 5
guess = [0] * 100
right = sum(t == g for t, g in zip(truth, guess))
print(right / 100)`, options: ['0.95', '0.05', '0.5', '0.0'], why: 'A model that always says 0 scores 95% and finds **none** of the 5 cases that matter. Look at recall.' },
  { id: 'missing', level: 'data', code: `import pandas as pd
print(pd.Series([10, None, 20]).mean())`, options: ['15.0', '10.0', 'nan', 'error'], why: 'pandas skips missing values, so it divides by 2 and not by 3. Count the missing ones before you trust a mean.' },
  { id: 'count-null', level: 'data', mode: 'sql', code: `-- 8 employees. Hasna has no salary yet.
SELECT COUNT(*), COUNT(salary) FROM employees;`, options: ['8 | 7', '8 | 8', '7 | 7', 'error'], why: '`COUNT(*)` counts rows. `COUNT(salary)` counts only the rows where salary is not NULL.' },
  { id: 'equals-null', level: 'data', mode: 'sql', code: `-- Hasna's salary is NULL.
SELECT COUNT(*) FROM employees WHERE salary = NULL;`, options: ['0', '1', '8', 'error'], why: 'NULL means "unknown", and nothing equals an unknown, not even NULL. Write `IS NULL`.' },
  { id: 'left-join', level: 'data', mode: 'sql', code: `-- 6 customers and 10 orders. Two customers never ordered.
SELECT COUNT(*)
FROM customers
LEFT JOIN orders ON orders.customer_id = customers.id;`, options: ['12', '10', '6', '60'], why: 'You get 10 rows for the orders, plus one row for each of the 2 customers without any. Joins can **add** rows.' },
  { id: 'softmax', level: 'data', code: `import math
scores = [1, 1, 1, 1]
total = sum(math.exp(s) for s in scores)
print([round(math.exp(s) / total, 2) for s in scores])`, options: ['[0.25, 0.25, 0.25, 0.25]', '[1.0, 1.0, 1.0, 1.0]', '[0.5, 0.5, 0.5, 0.5]', '[2.72, 2.72, 2.72, 2.72]'], why: 'This is softmax. Equal scores give equal chances, and the chances always add up to 1.' },
]
