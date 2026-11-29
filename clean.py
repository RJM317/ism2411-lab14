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

# --- Exercise 3 ---
print("Before:", df.shape)

# Drop rows that are missing essential identifiers. An order without an ID cant be reliably tracked.

df = df.dropna(subset=["order_id", "order_date"])

# Filled the missing quantity values with the column mean. Quantity is numeric and only a small number of values are missing.

df["quantity_sold"] = df["quantity_sold"].fillna(
    df["quantity_sold"].mean()
)

print("After:", df.shape)

print(df.isnull().sum())

# --- Exercise 4 ---
