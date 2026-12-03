# Умный анализатор расходов

Веб-приложение для учёта расходов с прогнозом трат на следующий месяц.

## Возможности
- добавление трат (сумма, категория, дата, комментарий) с проверкой ввода
- общая сумма и разбивка по категориям
- прогноз расходов на следующий месяц (нейросеть MLPRegressor, scikit-learn)

## Технологии
Python, Flask, SQLite, pandas, scikit-learn, Bootstrap, GitHub, Render

## Запуск локально
pip install -r requirements.txt
python app.py
Открыть в браузере: http://127.0.0.1:5000

## Структура
app.py (сервер), model.py (модель), analytics.py (аналитика),
generate_data.py (генерация данных), templates/index.html (страница)

## Ссылка на проект
https://expence-tracker-9dsj.onrender.com/