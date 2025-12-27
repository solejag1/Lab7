import sqlite3

conn = sqlite3.connect("my.db")
cur = conn.cursor()

cur.execute("CREATE TABLE IF NOT EXISTS users (id INTEGER, name TEXT)")

users_list = [
    (10, 'Дмитрий'),
    (11, 'Ольга'),
    (12, 'Артем'),
    (13, 'Ирина')
]

cur.executemany("INSERT INTO users (id, name) VALUES (?, ?)", users_list)

conn.commit()

cur.execute("SELECT * FROM users")
for row in cur.fetchall():
    print(row)

conn.close()