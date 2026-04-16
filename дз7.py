import sqlite3

conn = sqlite3.connect("products.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS products (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    price REAL NOT NULL
)
""")

cursor.execute("DELETE FROM products")

products = [
    ("Phone", 1200),
    ("Book", 300),
    ("Laptop", 2500),
    ("Pen", 50),
    ("Headphones", 800)
]

cursor.executemany("INSERT INTO products (name, price) VALUES (?, ?)", products)

print("\nВсе товары:")
cursor.execute("SELECT * FROM products")
for row in cursor.fetchall():
    print(row)

print("\nТовары с ценой > 500:")
cursor.execute("SELECT * FROM products WHERE price > 500")
for row in cursor.fetchall():
    print(row)

print("\nТолько name и price:")
cursor.execute("SELECT name, price FROM products")
for row in cursor.fetchall():
    print(row)

cursor.execute("DELETE FROM products WHERE id = 2")
conn.commit()

print("\nПосле удаления товара с id = 2:")
cursor.execute("SELECT * FROM products")
for row in cursor.fetchall():
    print(row)

conn.close()