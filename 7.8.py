import sqlite3

conn = sqlite3.connect("my.db")
cur = conn.cursor()

cur.execute("CREATE TABLE IF NOT EXISTS users (id INTEGER, name TEXT)")
cur.execute("CREATE TABLE IF NOT EXISTS orders (order_id INTEGER, user_id INTEGER, product TEXT)")

users_data = [(1, 'Иван'), (2, 'Алексей'), (3, 'Мария')]
orders_data = [(101, 1, 'Ноутбук'), (102, 2, 'Телефон'), (103, 1, 'Мышь')]

cur.executemany("INSERT INTO users VALUES (?, ?)", users_data)
cur.executemany("INSERT INTO orders VALUES (?, ?, ?)", orders_data)

query = """
SELECT users.name, orders.product
FROM users
JOIN orders ON users.id = orders.user_id
"""

cur.execute(query)
for row in cur.fetchall():
    print(f"Покупатель: {row[0]} | Товар: {row[1]}")

conn.commit()
conn.close()