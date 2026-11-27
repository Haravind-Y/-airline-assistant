
import sqlite3

# Connect to database (creates it if it doesn't exist)
conn = sqlite3.connect("prices.db")

# Create cursor
cursor = conn.cursor()

# Create table
cursor.execute("""
    CREATE TABLE IF NOT EXISTS prices (
        city TEXT PRIMARY KEY,
        price REAL
    )
""")

# Insert sample flight prices
prices = [
    ("london", 450),
    ("paris", 380),
    ("tokyo", 620),
    ("singapore", 290),
    ("dubai", 350),
    ("new york", 750),
    ("sydney", 680),
    ("delhi", 120)
]

cursor.executemany(
    "INSERT OR REPLACE INTO prices (city, price) VALUES (?, ?)",
    prices
)

# Save changes
conn.commit()

# Close connection
conn.close()

print("Database created successfully!")
