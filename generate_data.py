import random, sqlite3
import pandas as pd
from datetime import date

random.seed(42)
categories = {"Еда": (1500, 6000, 25), "Транспорт": (300, 1500, 15),
              "Учёба": (1000, 8000, 3), "Развлечения": (1000, 10000, 5),
              "Связь": (2000, 4000, 1)}
rows = []
for i in range(12):
    year = 2025 + (10 + i) // 12
    month = (10 + i) % 12 + 1
    growth = 1 + 0.02 * i
    for cat, (lo, hi, n) in categories.items():
        for _ in range(n):
            day = random.randint(1, 28)
            amount = round(random.randint(lo, hi) * growth)
            rows.append([amount, cat, date(year, month, day).isoformat(), ""])

df = pd.DataFrame(rows, columns=["amount", "category", "date", "comment"])
df.to_csv("expenses.csv", index=False)
conn = sqlite3.connect("expenses.db")
df.to_sql("expenses", conn, if_exists="append", index=False)
conn.close()
print("Добавлено записей:", len(df))