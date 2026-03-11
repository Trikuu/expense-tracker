from flask import Flask, render_template, request, redirect
import sqlite3
from datetime import datetime, timedelta

app = Flask(__name__)


def create_db():
    conn = sqlite3.connect("expenses.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS expenses(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        date TEXT,
        category TEXT,
        amount REAL,
        note TEXT
    )
    """)

    conn.commit()
    conn.close()


create_db()


@app.route("/")
def index():

    conn = sqlite3.connect("expenses.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM expenses")
    data = cursor.fetchall()

    total = sum(row[3] for row in data)

    # Category graph
    cursor.execute("SELECT category, SUM(amount) FROM expenses GROUP BY category")
    category_data = cursor.fetchall()

    categories = [row[0] for row in category_data]
    amounts = [row[1] for row in category_data]

    # Monthly graph
    cursor.execute("""
    SELECT strftime('%Y-%m', date), SUM(amount)
    FROM expenses
    GROUP BY strftime('%Y-%m', date)
    """)
    monthly_data = cursor.fetchall()

    months = [row[0] for row in monthly_data]
    monthly_amounts = [row[1] for row in monthly_data]

    # Monthly comparison
    now = datetime.now()
    this_month = now.strftime("%Y-%m")

    cursor.execute("""
    SELECT SUM(amount) FROM expenses
    WHERE strftime('%Y-%m', date)=?
    """, (this_month,))
    this_month_total = cursor.fetchone()[0] or 0

    last_month_date = now.replace(day=1) - timedelta(days=1)
    last_month = last_month_date.strftime("%Y-%m")

    cursor.execute("""
    SELECT SUM(amount) FROM expenses
    WHERE strftime('%Y-%m', date)=?
    """, (last_month,))
    last_month_total = cursor.fetchone()[0] or 0

    if last_month_total > 0:
        percent_change = round(((this_month_total - last_month_total) / last_month_total) * 100, 2)
    else:
        percent_change = 0

    conn.close()

    return render_template(
        "index.html",
        expenses=data,
        total=total,
        categories=categories,
        amounts=amounts,
        months=months,
        monthly_amounts=monthly_amounts,
        this_month=this_month_total,
        last_month=last_month_total,
        change=percent_change
    )


@app.route("/add", methods=["POST"])
def add():

    date = request.form["date"]
    category = request.form["category"]
    amount = request.form["amount"]
    note = request.form["note"]

    conn = sqlite3.connect("expenses.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO expenses(date,category,amount,note) VALUES (?,?,?,?)",
        (date, category, amount, note)
    )

    conn.commit()
    conn.close()

    return redirect("/")


@app.route("/delete/<int:id>")
def delete(id):

    conn = sqlite3.connect("expenses.db")
    cursor = conn.cursor()

    cursor.execute("DELETE FROM expenses WHERE id=?", (id,))
    conn.commit()

    conn.close()

    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)