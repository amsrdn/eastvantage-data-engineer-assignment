import sqlite3
import pandas as pd

conn = sqlite3.connect("data/sales.db")

customers = pd.read_sql("SELECT * FROM customer", conn)
sales = pd.read_sql("SELECT * FROM sales", conn)
orders = pd.read_sql("SELECT * FROM orders", conn)
items = pd.read_sql("SELECT * FROM items", conn)

df = customers.merge(sales, on="customer_id") \
              .merge(orders, on="sales_id") \
              .merge(items, on="item_id")

df["quantity"] = df["quantity"].fillna(0)
df = df[(df["age"] >= 18) & (df["age"] <= 35)]

result = df.groupby(
    ["customer_id", "age", "item_name"]
)["quantity"].sum().reset_index()

result = result[result["quantity"] > 0]
result.columns = ["Customer", "Age", "Item", "Quantity"]
result.to_csv("output/output_pandas.csv", sep=";", index=False)
conn.close()
print("Pandas solution exported to output/output_pandas.csv")