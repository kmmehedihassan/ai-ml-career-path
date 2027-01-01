import sqlite3

import pytest
from helper import load

m = load("ex02_sql")


@pytest.fixture
def db():
    con = sqlite3.connect(":memory:")
    con.executescript("""
        CREATE TABLE employees(id INTEGER, name TEXT, department TEXT, salary INTEGER);
        INSERT INTO employees VALUES
            (1,'Asha','AI',900),(2,'Ben','AI',900),(3,'Chen','AI',700),
            (4,'Dipa','Ops',500),(5,'Eli','Ops',400);
        CREATE TABLE customers(id INTEGER, name TEXT);
        INSERT INTO customers VALUES (1,'Zara'),(2,'Omar'),(3,'Nila');
        CREATE TABLE orders(id INTEGER, customer_id INTEGER, order_date TEXT, amount INTEGER);
        INSERT INTO orders VALUES
            (3,1,'2026-01-01',10),(1,1,'2026-01-02',20),(2,1,'2026-01-02',5);
    """)
    yield con
    con.close()


def test_second_highest(db):
    assert db.execute(m.second_highest_salary()).fetchall() == [(700,)]


def test_second_highest_missing(db):
    db.execute("DELETE FROM employees WHERE salary <> 900")
    assert db.execute(m.second_highest_salary()).fetchall() == [(None,)]


def test_customers_without_orders(db):
    rows = db.execute(m.customers_without_orders()).fetchall()
    assert rows == [("Nila",), ("Omar",)]


def test_top_earners_keep_ties(db):
    assert db.execute(m.top_earner_per_department()).fetchall() == [
        ("AI", "Asha", 900), ("AI", "Ben", 900), ("Ops", "Dipa", 500)]


def test_running_total(db):
    assert db.execute(m.running_total()).fetchall() == [(3, 10), (1, 30), (2, 35)]
