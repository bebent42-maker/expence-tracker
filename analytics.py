import sqlite3
import pandas as pd

conn = sqlite3.connect("expenses.db")
df = pd.read_sql("SELECT * FROM expenses", conn)
conn.close()

total = df["amount"].sum()
print("Общая сумма:", total)
print("Средние траты по категориям:")
print(df.groupby("category")["amount"].mean().round(0))
print("Доля категорий, %:")
print((df.groupby("category")["amount"].sum() / total * 100).round(1))