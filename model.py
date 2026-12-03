import os
import sqlite3
import joblib
import numpy as np
import pandas as pd
from sklearn.neural_network import MLPRegressor
from sklearn.metrics import mean_absolute_error

SCALE = 100000
MODEL_FILE = "model.pkl"


def monthly_totals():
    conn = sqlite3.connect("expenses.db")
    df = pd.read_sql("SELECT amount, date FROM expenses", conn)
    conn.close()
    months = pd.to_datetime(df["date"]).dt.to_period("M")
    return df.groupby(months)["amount"].sum().sort_index().values.astype(float)


def train():
    m = monthly_totals()
    X = np.array([[m[i - 2], m[i - 1]] for i in range(2, len(m))]) / SCALE
    y = m[2:] / SCALE
    split = len(X) - 3
    model = MLPRegressor(hidden_layer_sizes=(16, 8), solver="lbfgs",
                         max_iter=5000, random_state=42)
    model.fit(X[:split], y[:split])
    mae_nn = mean_absolute_error(y[split:], model.predict(X[split:])) * SCALE
    baseline = [y[:split].mean()] * (len(y) - split)
    mae_base = mean_absolute_error(y[split:], baseline) * SCALE
    print(f"MAE нейросети: {mae_nn:.0f}")
    print(f"MAE baseline (среднее): {mae_base:.0f}")
    model.fit(X, y)
    joblib.dump(model, MODEL_FILE)
    print("Модель сохранена в", MODEL_FILE)


def predict_next_month():
    m = monthly_totals()
    if len(m) < 2:
        return 0
    if not os.path.exists(MODEL_FILE):
        return round(float(m.mean()))
    model = joblib.load(MODEL_FILE)
    x = np.array([[m[-2], m[-1]]]) / SCALE
    return round(float(model.predict(x)[0]) * SCALE)


if __name__ == "__main__":
    train()
    print("Прогноз на следующий месяц:", predict_next_month())