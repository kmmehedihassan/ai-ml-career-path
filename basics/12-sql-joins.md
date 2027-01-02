# SQL: joins and windows

> **In one line:** a join puts two tables side by side, and a window looks at the neighbours without losing any rows.

**Level:** medium. **Time:** 75 minutes. **You need:** [the first SQL lesson](11-sql.md).

## 1. Why two tables?

If each order also stored the customer's name and city, you would write "Zara, Dhaka" four times. When Zara moves, you must fix four rows, and forget one. So each fact lives in **one place**, and orders only keep a number: `customer_id`.

A **join** brings them together when you need both.

![Customers on the left and orders on the right, with lines between equal numbers. INNER JOIN keeps only rows with a line. LEFT JOIN also keeps Rafi, who has no orders, with an empty place](../figures/sql-joins.svg)

## 2. INNER JOIN: only those with a partner

```sql
SELECT customers.name, orders.amount
FROM customers
JOIN orders ON orders.customer_id = customers.id
ORDER BY orders.id
LIMIT 4;
```

`ON` says which rows belong together. Zara appears several times, once for each of her orders. That is normal.

Short names keep it readable:

```sql
SELECT c.name, SUM(o.amount) AS spent
FROM customers AS c
JOIN orders AS o ON o.customer_id = c.id
GROUP BY c.id, c.name
ORDER BY spent DESC;
```

Group by the **id** as well as the name, because two customers can both be called Zara.

## 3. LEFT JOIN: keep everyone on the left

Rafi and Imran never ordered, so an INNER JOIN hides them. A LEFT JOIN keeps them, with NULL where the order would be:

```sql
SELECT c.name, COUNT(o.id) AS orders
FROM customers AS c
LEFT JOIN orders AS o ON o.customer_id = c.id
GROUP BY c.id, c.name
ORDER BY orders, c.name;
```

Count `o.id`, and not `*`. `COUNT(*)` counts rows, and Rafi has one row, the one with the empty place. He would get a 1.

**Find who is missing**, a famous interview question:

```sql
SELECT c.name
FROM customers AS c
LEFT JOIN orders AS o ON o.customer_id = c.id
WHERE o.id IS NULL;
```

## 4. Two traps

- **A condition in the wrong place.** With a LEFT JOIN, `WHERE o.amount > 500` throws Rafi out again, because his amount is NULL. Put the condition in the `ON` part instead.
- **Rows that multiply.** Join orders to customers *and* to payments, and an order with two payments is counted twice. When a sum looks too big, count the rows before and after each join.

## 5. A question inside a question

```sql
SELECT name, salary
FROM employees
WHERE salary > (SELECT AVG(salary) FROM employees);
```

The inner query runs first and gives one number. For longer ones, give the step a name with `WITH`:

```sql
WITH spending AS (
    SELECT customer_id, SUM(amount) AS spent
    FROM orders
    GROUP BY customer_id
)
SELECT c.name, s.spent
FROM spending AS s
JOIN customers AS c ON c.id = s.customer_id
WHERE s.spent > 1000;
```

Now it reads from top to bottom, like a recipe.

## 6. Windows: compare with your neighbours

`GROUP BY` squeezes a pile into one row. A **window function** looks at the pile, but **keeps every row**.

![On the left, GROUP BY turns three rows into one. On the right, a window keeps the three rows and adds a column with the rank](../figures/sql-window.svg)

```sql
SELECT department, name, salary,
       RANK() OVER (PARTITION BY department ORDER BY salary DESC) AS place
FROM employees
WHERE salary IS NOT NULL;
```

`PARTITION BY` makes the piles, and `ORDER BY` sorts inside each pile. Asha and Babul earn the same, so both are first:

| Function | Places for 90, 90, 70 |
| --- | --- |
| `ROW_NUMBER()` | 1, 2, 3 |
| `RANK()` | 1, 1, 3 |
| `DENSE_RANK()` | 1, 1, 2 |

A running total is a window too:

```sql
SELECT order_date, amount,
       SUM(amount) OVER (ORDER BY order_date) AS so_far
FROM orders;
```

## Your turn

### Your turn: Who bought for more than 700?

Show the customer's `name` and the `amount` of each order above 700, biggest first.

```sql
SELECT o.customer_id, o.amount
FROM orders AS o
WHERE o.amount > 700
ORDER BY o.amount DESC;
```

It should print:

```text
name | amount
Nila | 1200
Nila | 950
Zara | 800
```

<details><summary>Show one answer</summary>

```sql
SELECT c.name, o.amount
FROM orders AS o
JOIN customers AS c ON c.id = o.customer_id
WHERE o.amount > 700
ORDER BY o.amount DESC;
```

</details>

### Your turn: Money from each city

Add up the orders of each city. Cities without orders must show 0. Hint: `COALESCE(x, 0)` gives 0 when x is NULL.

```sql
SELECT c.city, SUM(o.amount) AS total
FROM customers AS c
JOIN orders AS o ON o.customer_id = c.id
GROUP BY c.city
ORDER BY total DESC, c.city;
```

It should print:

```text
city | total
Dhaka | 4350
Khulna | 1000
Rajshahi | 0
Sylhet | 0
```

<details><summary>Show one answer</summary>

```sql
SELECT c.city, COALESCE(SUM(o.amount), 0) AS total
FROM customers AS c
LEFT JOIN orders AS o ON o.customer_id = c.id
GROUP BY c.city
ORDER BY total DESC, c.city;
```

</details>

### Your turn: The best paid in each department

Show one person for each department: the highest salary. If two people are equal, take the name that comes first. Use `ROW_NUMBER()` in a `WITH` step, then keep number 1.

```sql
SELECT department, name, salary
FROM employees
ORDER BY department;
```

It should print:

```text
department | name | salary
AI | Asha | 90000
Sales | Farida | 61000
Support | Dipa | 50000
```

<details><summary>Show one answer</summary>

```sql
WITH ranked AS (
    SELECT department, name, salary,
           ROW_NUMBER() OVER (PARTITION BY department ORDER BY salary DESC, name) AS place
    FROM employees
)
SELECT department, name, salary
FROM ranked
WHERE place = 1
ORDER BY department;
```

</details>

## Check yourself

1. What does a LEFT JOIN keep that an INNER JOIN drops?
2. Why is `COUNT(*)` wrong when you count orders after a LEFT JOIN?
3. What is the difference between `GROUP BY` and a window function?

<details>
<summary>Answers</summary>

1. Rows on the left that have no partner. Their right side is NULL.
2. It counts the row with the empty place, so a customer without orders gets 1. Count `o.id`.
3. `GROUP BY` gives one row for each group. A window function keeps every row and adds a column.

</details>

**Next:** [NumPy: whole columns at once](13-numpy.md)
