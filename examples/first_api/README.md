# Your first API

The expense tracker from week 4, behind an API. There is **no model in it, on purpose**. Learn the door first, and every later project becomes easier. Read [lesson 13](../../lessons/13-python-for-backends.md) first.

## Run it

```bash
cd examples/first_api
pip install -r requirements.txt
fastapi dev expenses_api.py
```

Open <http://127.0.0.1:8000/docs>. FastAPI wrote that page from the type hints. Press "Try it out" and add your breakfast.

Or, in another terminal:

```bash
curl -X POST http://127.0.0.1:8000/expenses \
  -H "Content-Type: application/json" \
  -d '{"item": "tea", "amount": 15, "category": "food"}'

curl http://127.0.0.1:8000/totals
```

## Test it

```bash
pip install pytest
pytest
```

## What to notice

| In the code | Why |
| --- | --- |
| `NewExpense` and `Expense` are separate | A caller may not choose the id or the date |
| `Literal["food", ...]` | A typing mistake becomes a clear error, and not a new category |
| `extra="forbid"` | `amuont` is refused, and not silently ignored |
| 201, 204, 404, 422 | Each tells the caller what happened without reading text |
| Each test gets its own empty file | Tests that share data fail in confusing ways |

## Its weak spot

Two people adding at the same moment could overwrite each other, because both read the file before either writes it. That is fine for one person, and a real problem for a product. A database solves it, and saying so in an interview is worth more than hiding it.

## Build your own

Don't copy this one. Use your own week 4 program, or a small idea: a reading list, a shop's stock, a class register.

- [ ] Three endpoints or more
- [ ] Bad input gets a clear error
- [ ] At least five tests, two of them for bad input
- [ ] A README that lets a friend run it
- [ ] It is on GitHub

**Go further:** store the data in SQLite and use your SQL from week 6. Then add an endpoint for the total of one month.
