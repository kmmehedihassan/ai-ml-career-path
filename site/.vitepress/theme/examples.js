// Small programs to open in the sandbox. Each one ends with something to change.
export const EXAMPLES = [
  { id: 'hello', group: 'First steps', title: 'Say hello', mode: 'python',
    task: 'Ask for a second thing, such as a city, and use it in the last line.',
    code: `name = input("What is your name? ")
print("Hello,", name)
print("Your name has", len(name), "letters")
` },
  { id: 'bill', group: 'First steps', title: 'Split a bill', mode: 'python',
    task: 'Add a 10% tip. Then type "three" for the people, and read the error.',
    code: `total = float(input("Total in taka: "))
people = int(input("How many people? "))

share = total / people
print(f"Each person pays {share:.2f} taka")
` },
  { id: 'table', group: 'First steps', title: 'A times table', mode: 'python',
    task: 'Ask the person which number they want. Then print all tables from 1 to 5.',
    code: `number = 7

for i in range(1, 11):
    print(number, "x", i, "=", number * i)
` },
  { id: 'guess', group: 'First steps', title: 'Guess the number (unfinished)', mode: 'python',
    task: 'It gives you one guess. Make it repeat until you win, then count the guesses.',
    code: `import random

secret = random.randint(1, 100)
guess = int(input("Guess a number from 1 to 100: "))

if guess == secret:
    print("You won!")
elif guess < secret:
    print("Too low")
else:
    print("Too high")
` },
  { id: 'dictionary', group: 'First steps', title: 'Count words', mode: 'python',
    task: 'Print only the words that appear more than once.',
    code: `text = "the cat saw the dog and the dog saw the bird"

counts = {}
for word in text.split():
    counts[word] = counts.get(word, 0) + 1

for word, count in counts.items():
    print(word, count)
` },
  { id: 'bug', group: 'First steps', title: 'Find three bugs', mode: 'python',
    task: 'Run it, read the error, fix one thing, and run it again. The answer should be 80.0.',
    code: `def average(marks):
    total = 0
    for mark in marks
        total = total + mark
    return total / len(mark)

print("Average: " + average([70, 80, 90]))
` },
  { id: 'pandas', group: 'Data', title: 'A table with pandas', mode: 'python',
    task: 'Find the day with the highest sales. Then add a column with sales per customer.',
    code: `import pandas as pd

shop = pd.DataFrame({
    "day": ["Sat", "Sun", "Mon", "Tue", "Wed", "Thu"],
    "customers": [40, 35, 22, 25, 30, 52],
    "sales": [8200, 7100, 4000, 5100, 6300, 11000],
})

print(shop)
print("Average sales:", shop["sales"].mean())
print(shop[shop["customers"] > 30])
` },
  { id: 'chart', group: 'Data', title: 'Draw a chart', mode: 'python',
    task: 'Change "bar" to "plot". Which one shows the busy day more clearly?',
    code: `import matplotlib.pyplot as plt

days = ["Sat", "Sun", "Mon", "Tue", "Wed", "Thu"]
sales = [8200, 7100, 4000, 5100, 6300, 11000]

plt.figure(figsize=(6, 3.5))
plt.bar(days, sales)
plt.title("Sales in one week")
plt.ylabel("taka")
plt.show()
` },
  { id: 'descent', group: 'Machine learning', title: 'Gradient descent, with a picture', mode: 'python',
    task: 'Set the learning rate to 0.01, then 0.45. What happens to the curve?',
    code: `import matplotlib.pyplot as plt

xs, ys = [1, 2], [2, 4]        # the answer is w = 2
learning_rate = 0.1

w, losses = 0, []
for step in range(20):
    loss = sum((w * x - y) ** 2 for x, y in zip(xs, ys)) / len(xs)
    slope = sum(2 * x * (w * x - y) for x, y in zip(xs, ys)) / len(xs)
    losses.append(loss)
    w = w - learning_rate * slope

print("w =", round(w, 3))
plt.figure(figsize=(6, 3.5))
plt.plot(losses, marker="o")
plt.xlabel("step")
plt.ylabel("loss")
` },
  { id: 'overfit', group: 'Machine learning', title: 'Train a model with scikit-learn', mode: 'python',
    task: 'Set max_depth to 2, then to None. When are the two scores far apart, and what is that called?',
    code: `from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

X, y = load_breast_cancer(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(X, y, random_state=0, stratify=y)

model = DecisionTreeClassifier(max_depth=4, random_state=0)
model.fit(X_train, y_train)

print("Score on data it studied:", round(model.score(X_train, y_train), 3))
print("Score on new data:       ", round(model.score(X_test, y_test), 3))
` },
  { id: 'temperature', group: 'Machine learning', title: 'How an LLM picks a word', mode: 'python',
    task: 'Try a temperature of 0.2, then 3. When does it become boring, and when silly?',
    code: `import math
import random

scores = {"rice": 3.0, "fish": 2.5, "noodles": 1.0, "bricks": -2.0}
temperature = 1.0

weights = {word: math.exp(s / temperature) for word, s in scores.items()}
total = sum(weights.values())
for word, weight in weights.items():
    print(f"{word:8} {weight / total:6.1%}")

print("\\nFor lunch I ate...")
print(random.choices(list(weights), list(weights.values()), k=8))
` },
  { id: 'api', group: 'Machine learning', title: 'A tiny API with FastAPI', mode: 'python',
    task: 'Send a price of -5. Then use Field(gt=0) so that the API refuses it.',
    code: `from fastapi import FastAPI
from fastapi.testclient import TestClient
from pydantic import BaseModel

app = FastAPI()

class Item(BaseModel):
    name: str
    price: float

@app.post("/items")
def add(item: Item):
    return {"added": item.name, "with_tax": item.price * 1.15}

# There is no network here, so a test client knocks on the door.
client = TestClient(app)
print(client.post("/items", json={"name": "tea", "price": 20}).json())
print(client.post("/items", json={"name": "tea", "price": "cheap"}).status_code)
` },
  { id: 'select', group: 'SQL', title: 'Choose rows', mode: 'sql',
    task: 'Show only the people who earn more than 60000. Where did Hasna go?',
    code: `SELECT name, salary
FROM employees
WHERE department = 'Sales'
ORDER BY salary DESC;
` },
  { id: 'group', group: 'SQL', title: 'Count and add up groups', mode: 'sql',
    task: 'Keep only departments with 3 or more people. You need HAVING.',
    code: `SELECT department,
       COUNT(*) AS people,
       AVG(salary) AS average_salary
FROM employees
GROUP BY department;
` },
  { id: 'join', group: 'SQL', title: 'Join two tables', mode: 'sql',
    task: 'Two customers never ordered. Change JOIN to LEFT JOIN to see them.',
    code: `SELECT customers.name, orders.order_date, orders.amount
FROM customers
JOIN orders ON orders.customer_id = customers.id
ORDER BY customers.name, orders.order_date;
` },
  { id: 'window', group: 'SQL', title: 'Rank inside a group', mode: 'sql',
    task: 'Replace RANK with DENSE_RANK, then ROW_NUMBER. Watch the AI department.',
    code: `SELECT department, name, salary,
       RANK() OVER (PARTITION BY department ORDER BY salary DESC) AS position
FROM employees
WHERE salary IS NOT NULL;
` },
]
