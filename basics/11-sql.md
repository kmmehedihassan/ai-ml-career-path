# SQL: ask a database

> **In one line:** describe the table you want to see, and the database works out how to find it.

**Level:** easy. **Time:** 60 minutes. **You need:** nothing. SQL runs in your browser here too.

![A table of employees. WHERE keeps some rows, SELECT keeps some columns, and the small table in the middle is the answer](../figures/sql-select.svg)

Every example uses the same three tables. Press **Try it** to run one.

| Table | Columns |
| --- | --- |
| `employees` | id, name, department, salary |
| `customers` | id, name, city |
| `orders` | id, customer_id, order_date, amount |

## 1. Choose columns

```sql
SELECT name, city
FROM customers;
```

`SELECT *` gives you every column. It is fine for looking around, but in real work name the columns you need.

## 2. Choose rows

```sql
SELECT name, salary
FROM employees
WHERE department = 'AI' AND salary > 80000;
```

| name | salary |
| --- | --- |
| Asha | 90000 |
| Babul | 90000 |

Text goes in **single** quotes. Equal is one `=` here, not two. Other useful questions:

- `WHERE city IN ('Dhaka', 'Khulna')`
- `WHERE amount BETWEEN 200 AND 500`
- `WHERE name LIKE 'A%'`, where `%` means "anything"

## 3. Sort, and take the top

```sql
SELECT id, amount
FROM orders
ORDER BY amount DESC
LIMIT 3;
```

`DESC` is big to small. Without `ORDER BY` the order is **not promised**, even if it looks right today.

## 4. Count and add up

```sql
SELECT COUNT(*) AS orders, SUM(amount) AS total, AVG(amount) AS average
FROM orders;
```

These squeeze many rows into one. `AS` gives the column a readable name.

## 5. One answer for each group

![Eight rows with three colours are sorted into three piles, and each pile becomes one row with its count](../figures/sql-group.svg)

```sql
SELECT department, COUNT(*) AS people, MAX(salary) AS highest
FROM employees
GROUP BY department;
```

| department | people | highest |
| --- | --- | --- |
| AI | 3 | 90000 |
| Sales | 3 | 61000 |
| Support | 2 | 50000 |

Read it as: make a pile for each department, then squeeze each pile into one row.

**The rule:** every column in `SELECT` must either be in `GROUP BY`, or be inside `COUNT`, `SUM`, `MAX` and so on. Otherwise the database can't know which row of the pile you mean.

## 6. WHERE or HAVING?

`WHERE` removes **rows**, before the piles are made. `HAVING` removes **piles**, after.

```sql
SELECT customer_id, COUNT(*) AS orders
FROM orders
WHERE amount >= 200
GROUP BY customer_id
HAVING COUNT(*) >= 2;
```

The database works in this order, and it explains most confusing errors: **FROM → WHERE → GROUP BY → HAVING → SELECT → ORDER BY → LIMIT**.

## 7. NULL means "we don't know"

Hasna's salary is missing. It isn't 0. It is unknown.

```sql
SELECT name FROM employees WHERE salary IS NULL;
```

`salary = NULL` finds nothing, ever, because nothing is equal to an unknown. Always write `IS NULL` or `IS NOT NULL`.

## Your turn

### Your turn: Big orders

Show the `id` and `amount` of all orders of 700 or more, biggest first.

```sql
SELECT id, amount
FROM orders;
```

It should print:

```text
id | amount
3 | 1200
7 | 950
5 | 800
9 | 700
```

<details><summary>Show one answer</summary>

```sql
SELECT id, amount
FROM orders
WHERE amount >= 700
ORDER BY amount DESC;
```

</details>

### Your turn: Customers in each city

Count the customers in each city. Show only cities with more than one.

```sql
SELECT city, COUNT(*) AS people
FROM customers;
```

It should print:

```text
city | people
Dhaka | 3
```

<details><summary>Show one answer</summary>

```sql
SELECT city, COUNT(*) AS people
FROM customers
GROUP BY city
HAVING COUNT(*) > 1;
```

</details>

## Check yourself

1. What is the difference between `WHERE` and `HAVING`?
2. Why does `WHERE salary = NULL` find nothing?
3. What must be true for a column in `SELECT` when you use `GROUP BY`?

<details>
<summary>Answers</summary>

1. `WHERE` filters rows before grouping. `HAVING` filters groups after it.
2. NULL means unknown, and an unknown is never equal to anything. Use `IS NULL`.
3. It is in `GROUP BY` too, or it is inside a function such as `COUNT` or `SUM`.

</details>

**Next:** [SQL: joins and windows](12-sql-joins.md)
