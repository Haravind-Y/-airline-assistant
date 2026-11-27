
import sqlite3

conn = sqlite3.connect("prices.db")
cursor = conn.cursor()

cursor.execute("SELECT * FROM prices")

rows = cursor.fetchall()

for row in rows:
    print(row)

conn.close()
