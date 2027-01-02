# A page for your model

> **In one line:** a small web page turns "it works in my terminal" into something a person can use.

**Level:** medium. **Time:** 90 minutes. **You need:** [a solid API](18-a-solid-api.md) and a computer.

![A question goes from the page to your server, and from there to the model. The answer comes back word by word. The key stays on the server](../figures/page-parts.svg)

Why learn this, if you want to work with AI? Because [45% of open AI engineer jobs](../career/market.md) mention TypeScript, JavaScript or a front end. You don't have to become a designer. You need enough to put your work in front of people.

The complete code is in the [chat page example](../examples/chat_page/README.md). Run it first, and then read how it works.

## 1. Three languages, three jobs

| Language | Its job | In a restaurant |
| --- | --- | --- |
| **HTML** | What is on the page | the table, the plates |
| **CSS** | How it looks | the tablecloth, the light |
| **JavaScript** | What happens when somebody does something | the waiter |

## 2. JavaScript, if you know Python

```js
const name = "Mina";              // const: this name is never used for something else
let count = 0;                    // let: this one may change
count += 1;

function greet(person) {          // curly brackets, where Python uses spaces
  if (person === "Mina") {        // three equal signs: same value and same kind
    return `Hello ${person}`;     // backticks work like an f-string
  }
  return "Hello";
}

const prices = [20, 35, 15];      // a list is called an array
const shop = { tea: 15 };         // a dictionary is called an object
console.log(greet(name), prices.length, shop.tea);
```

Try it now: press F12 in your browser, open **Console**, and paste it.

Use `===` and not `==`. With two signs, JavaScript says that `"5" == 5` is true, and that has confused people for thirty years.

## 3. Listen to the person

```js
const form = document.getElementById("form");
const question = document.getElementById("question");

form.addEventListener("submit", (event) => {
  event.preventDefault();          // don't reload the page
  const text = question.value.trim();
  if (!text) return;
  show(text, "me");
  question.value = "";
  ask(text);
});
```

`addEventListener` means: **when this happens, do that**. Your program no longer runs from top to bottom. It waits, like a waiter at the door.

## 4. Call your server

`fetch` sends a request. It works like `requests` in Python, but you must `await` the answer:

```js
const answer = await fetch("/chat", {
  method: "POST",
  headers: { "Content-Type": "application/json" },
  body: JSON.stringify({ text }),
});
if (!answer.ok) {
  // the server said 422, 503 or something else
}
```

**A surprise for everybody:** `fetch` doesn't complain when the server answers with an error. It only fails when there is no connection. Always look at `answer.ok`.

## 5. Show the answer while it is being written

A model needs seconds for a long answer. Show each piece as it arrives, and waiting feels short. ([Lesson 14](../lessons/14-calling-an-llm-api.md) explains why.)

On the server:

```python
from fastapi import FastAPI
from fastapi.responses import StreamingResponse
from fastapi.testclient import TestClient

app = FastAPI()

async def pieces():
    for word in "We open at nine".split():
        yield word + " "               # here comes your model's stream

@app.get("/chat")
async def chat():
    return StreamingResponse(pieces(), media_type="text/plain")

print(TestClient(app).get("/chat").text)
```

```text
We open at nine 
```

In the page:

```js
const reader = answer.body.pipeThrough(new TextDecoderStream()).getReader();
while (true) {
  const { value, done } = await reader.read();
  if (done) break;
  reply.textContent += value;
}
```

## 6. Three things that go wrong in public

**A key in the page.** Everything in the browser can be read by the visitor. If your model's key is in `chat.js`, it is public, and somebody else will use it on your bill. The key stays on **your server**.

**Text that is really code.** A visitor types `<img src=x onerror=...>`, or the model writes it. With `innerHTML` the browser **runs** it. With `textContent` it is only shown:

```js
p.innerHTML = text;      // dangerous
p.textContent = text;    // safe
```

**Silence.** The model is slow, the connection drops, and the page says nothing. Plan for four situations, and try each one: waiting, answering, "I don't know", and trouble. Say what the person can do next: "No connection. Try again."

## 7. What is TypeScript?

JavaScript with type hints. The editor then finds mistakes before your visitors do. You already know the idea from [lesson 13](../lessons/13-python-for-backends.md):

```ts
type Reply = { text: string; source: string | null };

async function ask(text: string): Promise<Reply> {
  const answer = await fetch("/ask", { method: "POST", body: JSON.stringify({ text }) });
  if (!answer.ok) throw new Error(`The server said ${answer.status}`);
  return (await answer.json()) as Reply;
}
```

Write `reply.sorce`, and the editor marks it red at once. `string | null` means that the source may be missing, so you can't forget that case.

One honest warning: `as Reply` is a promise that **you** make. Nobody checks it while the page runs. Check what comes from outside, as Pydantic does on the server.

**React** is the next step, and many job posts name it. It keeps the page and your data in agreement, so you don't change each piece by hand. Learn it when your page has more than three moving parts, and not before.

## Do it now

1. Run the [chat page example](../examples/chat_page/README.md). Type `crash`, and switch off your internet. What does it say?
2. Replace `find_answer` with your RAG project from week 23.
3. Show the **source** under each answer.
4. Add two buttons, "Helpful" and "Wrong", and save the click with the question. Those clicks become your next test questions.
5. Give it to somebody on **their phone**, and say nothing while they use it.

## Check yourself

1. Why must the key of your model stay on the server?
2. What does `fetch` do when the server answers with a 500?
3. What is the difference between `innerHTML` and `textContent`?

<details>
<summary>Answers</summary>

1. Everybody can read what is in the browser, so a key there is public, and others can spend your money.
2. Nothing special. It gives you the answer as usual, and you have to look at `answer.ok`.
3. `innerHTML` runs the text as part of the page, which can be dangerous. `textContent` only shows it.

</details>

**Back to:** [all basics](README.md)
