# Reflection Questions:
# 1.) For me, filling missing values feels the mos ambiguous because it introduces estimated data into the datset. Before making that call on real data I would want to know why the values were missing.
# 2.) I think so, I explained both what I changed along with why I made that decision so someone without the data set should be able to comprehend it.
# 3.) The most suprising thing for me was finding the max value of quantity sold to be 9999. As compared to the rest of the dataset it was obviously out of place and needed to be fixed.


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
df["order_date"] = pd.to_datetime(
df["order_date"],
errors="coerce"
)

print("NaT dates:", df["order_date"].isna().sum())

df["unit_price"] = df["unit_price"].str.replace("$", "", regex=False)
df["unit_price"] = df["unit_price"].str.replace(",", "", regex=False).astype(float)

df["quantity_sold"] = df["quantity_sold"].astype(int)

df["revenue"] = (
df["unit_price"] *
df["quantity_sold"]
).round(2)

print(df.dtypes)

# --- Exercise 5 ---
print(df.duplicated().sum())

df = df.drop_duplicates()

print(df.shape)

# --- Exercise 6 ---
print(df.describe())

# Quantity sold has a max value of 9999 which is alot larger than normal sales.
# Revenue has negative values which are likely returns or refunds where the money was returned to the customers.

# The negative values have a legitimate business explanation so that will be kept but the max 9999 value is most certainly an error and will be fixed.

df = df[df["quantity_sold"] != 9999]

print(df.shape)

# --- Exercise 7 ---
df.to_csv("data/clean_sales.csv", index=False)

test = pd.read_csv("data/clean_sales.csv")

test.info()

test = pd.read_csv(
    "data/clean_sales.csv",
    parse_dates=["order_date"]
)

test.info()
