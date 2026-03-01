# Eastvantage Data Engineer Assignment

## Objective
Extract total quantities of items purchased per customer aged 18–35.

## Tech Used
Python
SQLite
Pandas

## Solutions
1. SQL aggregation
2. Pandas data transformation

## Output
CSV file with semicolon delimiter (;)

## Data Model

customer
--------
customer_id (PK)
age

sales
-----
sales_id (PK)
customer_id (FK)

orders
------
order_id (PK)
sales_id (FK)
item_id (FK)
quantity

item
----
item_id (PK)
item_name