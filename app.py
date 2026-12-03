import sqlite3
from datetime import date
from flask import Flask, render_template, request, redirect, url_for, flash
from model import predict_next_month

app = Flask(__name__)
app.secret_key = "dev-key"
CATEGORIES = ["Еда", "Транспорт", "Учёба", "Развлечения", "Связь"]


def get_db():
    conn = sqlite3.connect("expenses.db")
    conn.row_factory = sqlite3.Row
    return conn


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        category = request.form.get("category", "").strip()
        d = request.form.get("date") or date.today().isoformat()
        comment = request.form.get("comment", "").strip()
        try:
            amount = float(request.form.get("amount", "").replace(",", "."))
        except ValueError:
            amount = None
        if amount is None or amount <= 0:
            flash("Сумма должна быть положительным числом")
        elif category not in CATEGORIES:
            flash("Выберите категорию из списка")
        else:
            conn = get_db()
            conn.execute(
                "INSERT INTO expenses (amount, category, date, comment) VALUES (?, ?, ?, ?)",
                (amount, category, d, comment))
            conn.commit()
            conn.close()
            flash("Трата добавлена")
        return redirect(url_for("index"))

    conn = get_db()
    rows = conn.execute("SELECT * FROM expenses ORDER BY date DESC, id DESC LIMIT 10").fetchall()
    total = conn.execute("SELECT COALESCE(SUM(amount), 0) FROM expenses").fetchone()[0]
    by_cat = conn.execute(
        "SELECT category, SUM(amount) AS s FROM expenses GROUP BY category ORDER BY s DESC").fetchall()
    conn.close()
    return render_template("index.html", rows=rows, total=total, by_cat=by_cat,
                           forecast=predict_next_month(), categories=CATEGORIES,
                           today=date.today().isoformat())


if __name__ == "__main__":
    app.run(debug=True)