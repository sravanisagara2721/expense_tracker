from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3
from datetime import date
from decimal import Decimal, InvalidOperation
import os
app = Flask(__name__)
app.secret_key = "change-this-secret-key"

DATABASE = "database.db"

CATEGORIES = [
    "Food",
    "Travel",
    "Shopping",
    "Education",
    "Entertainment",
    "Other"
]


def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


def create_table():
    conn = get_db_connection()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            category TEXT NOT NULL,
            amount REAL NOT NULL,
            expense_date TEXT NOT NULL
        )
    """)

    conn.commit()

    tables = conn.execute("""
        SELECT name FROM sqlite_master
        WHERE type='table'
    """).fetchall()

    print("DATABASE PATH:", os.path.abspath(DATABASE))
    print("AVAILABLE TABLES:", [row["name"] for row in tables])

    conn.close()


@app.route("/")
def index():

    category = request.args.get("category", "")

    conn = get_db_connection()

    if category in CATEGORIES:
        expenses = conn.execute("""
            SELECT * FROM expenses
            WHERE category = ?
            ORDER BY expense_date DESC, id DESC
        """, (category,)).fetchall()
    else:
        category = ""
        expenses = conn.execute("""
            SELECT * FROM expenses
            ORDER BY expense_date DESC, id DESC
        """).fetchall()

    total = conn.execute("""
        SELECT COALESCE(SUM(amount), 0)
        FROM expenses
    """).fetchone()[0]

    category_totals = conn.execute("""
        SELECT category, SUM(amount) AS total
        FROM expenses
        GROUP BY category
        ORDER BY total DESC
    """).fetchall()

    conn.close()

    return render_template(
        "index.html",
        expenses=expenses,
        total=total,
        category_totals=category_totals,
        categories=CATEGORIES,
        selected_category=category
    )


@app.route("/add", methods=["GET", "POST"])
def add_expense():

    if request.method == "POST":

        title = request.form["title"].strip()
        category = request.form["category"]
        amount = request.form["amount"]
        expense_date = request.form["expense_date"]

        try:
            amount = Decimal(amount)

            if not amount.is_finite() or amount <= 0:
                raise ValueError

            if not title or category not in CATEGORIES:
                raise ValueError

            date.fromisoformat(expense_date)

            conn = get_db_connection()

            conn.execute("""
                INSERT INTO expenses
                (title, category, amount, expense_date)
                VALUES (?, ?, ?, ?)
            """, (
                title,
                category,
                float(amount),
                expense_date
            ))

            conn.commit()
            conn.close()

            flash("Expense added successfully!")

            return redirect(url_for("index"))

        except (ValueError, InvalidOperation):
            flash("Please enter valid expense details.")

    return render_template(
        "add_expense.html",
        categories=CATEGORIES,
        today=date.today().isoformat()
    )


@app.route("/delete/<int:id>", methods=["POST"])
def delete_expense(id):

    conn = get_db_connection()

    conn.execute(
        "DELETE FROM expenses WHERE id = ?",
        (id,)
    )

    conn.commit()
    conn.close()

    flash("Expense deleted successfully!")

    return redirect(url_for("index"))


if __name__ == "__main__":
    create_table()
    app.run(debug=True)