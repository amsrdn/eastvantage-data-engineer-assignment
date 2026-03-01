import sqlite3
import pandas as pd

conn = sqlite3.connect("data/sales.db")

query = """
SELECT
c.customer_id AS Customer,
c.age AS Age,
i.item_name AS Item,
SUM(COALESCE(o.quantity,0)) AS Quantity
FROM customer c
JOIN sales s ON c.customer_id = s.customer_id
JOIN orders o ON s.sales_id = o.sales_id
JOIN item i ON o.item_id = i.item_id
WHERE c.age BETWEEN 18 AND 35
GROUP BY c.customer_id, c.age, i.item_name
HAVING SUM(COALESCE(o.quantity,0)) > 0
ORDER BY c.customer_id
"""

df = pd.read_sql_query(query, conn)

df.to_csv("output/output_sql.csv", sep=";", index=False)

conn.close()

print("CSV generated successfully")