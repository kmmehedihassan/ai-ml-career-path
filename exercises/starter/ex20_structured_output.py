"""Exercise 20: get trustworthy data out of messy LLM replies."""

import json
import re


def extract_json(reply):
    """Return the first JSON object found in the reply, as a dict.

    Models often wrap JSON in chat or code fences, so start at each "{" in turn
    and return the first one that parses. Raise ValueError if none does.
    Hint: json.JSONDecoder().raw_decode(text, start) ignores trailing text.
    """
    raise NotImplementedError("your turn")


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
    raise NotImplementedError("your turn")


def ask_until_valid(model, prompt, max_tries=3):
    """Call model(prompt) until it returns a valid invoice, then return it.

    After a failure, call again with the original prompt plus "\\nFix this: "
    and the problem: the ValueError text, or the problems joined with "; ".
    Raise RuntimeError after max_tries calls.
    """
    raise NotImplementedError("your turn")
