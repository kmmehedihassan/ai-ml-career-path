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
    return """
        SELECT MAX(salary)
        FROM employees
        WHERE salary < (SELECT MAX(salary) FROM employees)
    """


def customers_without_orders():
    """Column: name. Customers who never ordered, sorted by name."""
    return """
        SELECT c.name
        FROM customers c
        LEFT JOIN orders o ON o.customer_id = c.id
        WHERE o.id IS NULL
        ORDER BY c.name
    """


def top_earner_per_department():
    """Columns: department, name, salary. Include ties.

    Sort by department, then name. Hint: a window function such as RANK().
    """
    return """
        SELECT department, name, salary
        FROM (
            SELECT department, name, salary,
                   RANK() OVER (PARTITION BY department ORDER BY salary DESC) AS rnk
            FROM employees
        )
        WHERE rnk = 1
        ORDER BY department, name
    """


def running_total():
    """Columns: id, running_total.

    Running sum of amount over ALL orders, by order_date, then id.
    """
    return """
        SELECT id,
               SUM(amount) OVER (
                   ORDER BY order_date, id
                   ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
               ) AS running_total
        FROM orders
        ORDER BY order_date, id
    """
