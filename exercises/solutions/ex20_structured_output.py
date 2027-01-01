"""Exercise 20: get trustworthy data out of messy LLM replies."""

import json
import re


def extract_json(reply):
    """Return the first JSON object found in the reply, as a dict.

    Models often wrap JSON in chat or code fences, so start at each "{" in turn
    and return the first one that parses. Raise ValueError if none does.
    Hint: json.JSONDecoder().raw_decode(text, start) ignores trailing text.
    """
    decoder = json.JSONDecoder()
    for match in re.finditer(r"\{", reply):
        try:
            return decoder.raw_decode(reply, match.start())[0]
        except json.JSONDecodeError:
            continue
    raise ValueError("no JSON object found")


def check_invoice(data):
    """Return a list of problems with an invoice dict. Empty means it is good.

    Check in this order and use exactly these messages:
      - "supplier is missing": not a string, or blank
      - "items are missing": not a list, or empty. If so, return at once
      - "total does not match items": total is not a number, or it differs by
        more than 0.01 from the sum of quantity * price over the items

    True and False are not numbers here. You may assume each item has numeric
    quantity and price.
    """
    problems = []
    supplier = data.get("supplier")
    if not isinstance(supplier, str) or not supplier.strip():
        problems.append("supplier is missing")
    items = data.get("items")
    if not isinstance(items, list) or not items:
        return problems + ["items are missing"]
    total = data.get("total")
    expected = sum(i["quantity"] * i["price"] for i in items)
    is_number = isinstance(total, (int, float)) and not isinstance(total, bool)
    if not is_number or abs(total - expected) > 0.01 + 1e-9:
        problems.append("total does not match items")
    return problems


def ask_until_valid(model, prompt, max_tries=3):
    """Call model(prompt) until it returns a valid invoice, then return it.

    After a failure, call again with the original prompt plus "\\nFix this: "
    and the problem: the ValueError text, or the problems joined with "; ".
    Raise RuntimeError after max_tries calls.
    """
    message = prompt
    for _ in range(max_tries):
        try:
            data = extract_json(model(message))
            problem = "; ".join(check_invoice(data))
        except ValueError as exc:
            problem = str(exc)
        if not problem:
            return data
        message = f"{prompt}\nFix this: {problem}"
    raise RuntimeError(f"no valid invoice after {max_tries} tries")
