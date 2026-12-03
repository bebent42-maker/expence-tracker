import sqlite3
conn = sqlite3.connect("expenses.db")
conn.execute("""CREATE TABLE IF NOT EXISTS expenses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    amount REAL NOT NULL,
    category TEXT NOT NULL,
    date TEXT NOT NULL,
    comment TEXT)""")
conn.commit()
conn.close()
print("Таблица создана")