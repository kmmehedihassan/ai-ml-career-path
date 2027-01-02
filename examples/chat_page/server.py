"""A chat page with a server behind it. The "model" is a stand-in, so it runs without a key.

    uvicorn server:app --reload          then open http://localhost:8000
"""

import asyncio
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse, StreamingResponse
from pydantic import BaseModel, Field

app = FastAPI()
HERE = Path(__file__).resolve().parent
ANSWERS = {
    "open": "We are open from 9 to 18, Saturday to Thursday. Friday is closed.",
    "return": "You can return anything within 14 days. Bring the receipt.",
}


class Question(BaseModel):
    text: str = Field(min_length=1, max_length=500)


def find_answer(text):
    for word, answer in ANSWERS.items():
        if word in text.lower():
            return answer
    return "I don't know. Please call us, and a person will help you."


async def one_word_at_a_time(answer):
    """A real model also sends its answer in small pieces. Put your model call here."""
    for word in answer.split(" "):
        yield word + " "
        await asyncio.sleep(0.04)


@app.post("/chat")
async def chat(question: Question):
    if "crash" in question.text.lower():        # type "crash" on the page to see how it handles trouble
        raise HTTPException(503, "The model is resting. Try again in a minute.")
    return StreamingResponse(one_word_at_a_time(find_answer(question.text)), media_type="text/plain")


@app.get("/")
def page():
    return FileResponse(HERE / "index.html")


@app.get("/chat.js")
def script():
    return FileResponse(HERE / "chat.js", media_type="text/javascript")
