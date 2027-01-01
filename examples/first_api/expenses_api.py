"""A first API: the expense tracker from week 4, behind a door others can use.

    fastapi dev expenses_api.py      then open http://127.0.0.1:8000/docs

There is no model here on purpose. Learn the door first.
"""

import json
import os
from datetime import date
from pathlib import Path
from typing import Literal

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, ConfigDict, Field

Category = Literal["food", "transport", "bills", "other"]


class NewExpense(BaseModel):
    """What a caller may send. Anything else is refused."""

    model_config = ConfigDict(extra="forbid")

    item: str = Field(min_length=1, max_length=100)
    amount: float = Field(gt=0, le=1_000_000)
    category: Category = "other"


class Expense(NewExpense):
    """What we store and send back. The server chooses the id and the date."""

    id: int
    day: date


app = FastAPI(title="Expenses API")
FILE = Path(os.environ.get("EXPENSES_FILE", "expenses.json"))


def load() -> list[Expense]:
    if not FILE.exists():
        return []
    return [Expense(**row) for row in json.loads(FILE.read_text(encoding="utf-8"))]


def save(expenses: list[Expense]) -> None:
    rows = [e.model_dump(mode="json") for e in expenses]
    FILE.write_text(json.dumps(rows, indent=2, ensure_ascii=False), encoding="utf-8")


@app.post("/expenses", status_code=201)
def add(new: NewExpense) -> Expense:
    expenses = load()
    next_id = max((e.id for e in expenses), default=0) + 1
    expense = Expense(id=next_id, day=date.today(), **new.model_dump())
    save([*expenses, expense])
    return expense


@app.get("/expenses")
def show(category: Category | None = None) -> list[Expense]:
    return [e for e in load() if category is None or e.category == category]


@app.get("/totals")
def totals() -> dict[str, float]:
    result: dict[str, float] = {}
    for e in load():
        result[e.category] = round(result.get(e.category, 0) + e.amount, 2)
    return result


@app.delete("/expenses/{expense_id}", status_code=204)
def remove(expense_id: int) -> None:
    expenses = load()
    left = [e for e in expenses if e.id != expense_id]
    if len(left) == len(expenses):
        raise HTTPException(404, f"There is no expense with id {expense_id}")
    save(left)
