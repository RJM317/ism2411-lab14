# --- Exercise 1 ---
import pandas as pd

df = pd.read_csv("data/messy_sales.csv")

df.info()

print(df.isnull().sum())

# Order ID has 31 missing values even though it should identify each order.
# Unit Price is stored as a string and has to be converted to a numeric type.
# Quantity sold has 94 missing values.

# --- Exercise 2 ---
df.columns = df.columns.str.lower().str.replace(" ", "_")

print(df.columns.tolist())
