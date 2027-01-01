"""Exercise 02: SQL. Each function returns a query string that runs on SQLite.

Tables:
    employees(id, name, department, salary)
    customers(id, name)
    orders(id, customer_id, order_date, amount)
"""


def second_highest_salary():
    """One row, one column: the second highest DISTINCT salary.

    Return NULL when there is no second salary.
    """
    raise NotImplementedError("your turn")


def customers_without_orders():
    """Column: name. Customers who never ordered, sorted by name."""
    raise NotImplementedError("your turn")


def top_earner_per_department():
    """Columns: department, name, salary. Include ties.

    Sort by department, then name. Hint: a window function such as RANK().
    """
    raise NotImplementedError("your turn")


def running_total():
    """Columns: id, running_total.

    Running sum of amount over ALL orders, by order_date, then id.
    """
    raise NotImplementedError("your turn")
