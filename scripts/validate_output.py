import pandas as pd

df = pd.read_csv("output/output_sql.csv", sep=";")

if df["Quantity"].dtype != "int64":
    raise ValueError("Quantity must be integer")

if (df["Quantity"] <= 0).any():
    raise ValueError("Quantity contains invalid values")

if not df["Age"].between(18,35).all():
    raise ValueError("Age outside valid range")

print("Output validation passed.")