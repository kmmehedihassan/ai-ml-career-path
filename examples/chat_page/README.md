# A chat page for your model

A small web page that sends a question, shows the answer word by word, and says clearly when something goes wrong. The model is a stand-in, so you don't need a key.

```bash
pip install -r examples/requirements.txt
cd examples/chat_page
uvicorn server:app --reload
```

Open `http://localhost:8000`, and ask "When are you open?". Then ask something it can't know. Then type `crash`, to see how the page handles trouble.

| File | What it does |
| --- | --- |
| [`server.py`](server.py) | Answers the question, and sends the answer in pieces |
| [`index.html`](index.html) | The page |
| [`chat.js`](chat.js) | Listens to the button, calls the server and shows the pieces |
| [`test_chat_page.py`](test_chat_page.py) | Five tests, two of them with bad input |

[Basics 22](../../basics/22-a-page-for-your-model.md) explains every part.

**Make it yours:** replace `find_answer` with your project from week 23. Keep the key of your model on the server, and never in `chat.js`, because anybody can read that file.
