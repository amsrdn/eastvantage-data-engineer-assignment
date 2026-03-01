import sqlite3

conn = sqlite3.connect("data/sales.db")
cursor = conn.cursor()

# Customer table
cursor.execute("""
CREATE TABLE customer (
    customer_id INTEGER PRIMARY KEY,
    age INTEGER
)
""")

# Items table
cursor.execute("""
CREATE TABLE item (
    item_id INTEGER PRIMARY KEY,
    item_name TEXT
)
""")

# Sales receipt table
cursor.execute("""
CREATE TABLE sales (
    sales_id INTEGER PRIMARY KEY,
    customer_id INTEGER,
    FOREIGN KEY(customer_id) REFERENCES customer(customer_id)
)
""")

# Order details table
cursor.execute("""
CREATE TABLE orders (
    order_id INTEGER PRIMARY KEY,
    sales_id INTEGER,
    item_id INTEGER,
    quantity INTEGER,
    FOREIGN KEY(sales_id) REFERENCES sales(sales_id),
    FOREIGN KEY(item_id) REFERENCES item(item_id)
)
""")

conn.commit()
conn.close()

print("Tables created successfully")

conn = sqlite3.connect("data/sales.db")
cursor = conn.cursor()

cursor.executemany(
    "INSERT INTO customer VALUES (?,?)",
    [(1,21),(2,23),(3,35)]
)

cursor.executemany(
    "INSERT INTO item VALUES (?,?)",
    [(1,'x'),(2,'y'),(3,'z')]
)

cursor.executemany(
    "INSERT INTO sales VALUES (?,?)",
    [(1,1),(2,1),(3,2),(4,3)]
)

cursor.executemany(
    "INSERT INTO orders VALUES (?,?,?,?)",
    [
        (1,1,1,5),
        (2,2,1,5),
        (3,3,1,1),
        (4,3,2,1),
        (5,3,3,1),
        (6,4,3,2)
    ]
)

conn.commit()
conn.close()

print("Sample data inserted")