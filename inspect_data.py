import pandas as pd

# Load the dataset
file_path = "data/raw/DataCoSupplyChainDataset.csv"

df = pd.read_csv(file_path, encoding="latin1", low_memory=False)

# 1. Dataset dimensions
print("\n--- DATASET DIMENSIONS ---")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])

# 2. Column names
print("\n--- COLUMN NAMES ---")
print(df.columns.tolist())

# 3. First five records
print("\n--- FIRST FIVE RECORDS ---")
print(df.head())

# 4. Last five records
print("\n--- Last FIVE RECORDS ---")
print(df.tail())

# 5. Data types
print("\n--- DATA TYPES ---")
print(df.dtypes)

# 6. Missing values
print("\n--- MISSING VALUES ---")
print(df.isnull().sum())

# 7. Duplicate records
print("\n--- DUPLICATE RECORDS ---")
print(df.duplicated().sum())

# BUSINESS DATA EXPLORATION

print("\n--- UNIQUE COUNTS ---")

print("Unique Orders:", df["Order Id"].nunique())
print("Unique Customers:", df["Customer Id"].nunique())
print("Unique Order Items:", df["Order Item Id"].nunique())

print("\n--- DELIVERY STATUS ---")
print(df["Delivery Status"].value_counts())

print("\n--- SHIPPING MODES ---")
print(df["Shipping Mode"].value_counts())

print("\n--- ORDER STATUS ---")
print(df["Order Status"].value_counts())

print("\n--- LATE DELIVERY RISK ---")
print(df["Late_delivery_risk"].value_counts())

print("\n--- DATE RANGE ---")

order_dates = pd.to_datetime(
    df["order date (DateOrders)"],
    format="mixed",
    errors="coerce"
)

print("Earliest Order:", order_dates.min())
print("Latest Order:", order_dates.max())


# DELIVERY DATA VALIDATION

print("\n--- DELIVERY STATUS VS LATE RISK ---")

print(pd.crosstab(
    df["Delivery Status"],
    df["Late_delivery_risk"]
))

print("\n--- ORDERS WITH MULTIPLE DELIVERY STATUSES ---")

status_check = df.groupby("Order Id")["Delivery Status"].nunique()

print("Orders with multiple delivery statuses:",
      (status_check > 1).sum())

print("\n--- SHIPPING TIME COMPARISON ---")

df["shipping_difference"] = (
    df["Days for shipping (real)"]
    - df["Days for shipment (scheduled)"]
)

print("Actual shipping days greater than scheduled:",
      (df["shipping_difference"] > 0).sum())

print("Actual shipping days equal to scheduled:",
      (df["shipping_difference"] == 0).sum())

print("Actual shipping days less than scheduled:",
      (df["shipping_difference"] < 0).sum())

print("\n--- SHIPPING DIFFERENCE SUMMARY ---")
print(df["shipping_difference"].describe())

# CHECK COLUMNS THAT NEED VERIFICATION

columns_to_check = [
    "Product Status",
    "Customer State",
    "Latitude",
    "Longitude",
    "Order Item Total",
    "Order Item Product Price",
    "Order Item Quantity"
]

for column in columns_to_check:
    print(f"\n--- {column} ---")
    print(df[column].value_counts().head(10))


# CHECK FINANCIAL CALCULATIONS

print("\n--- FINANCIAL VALIDATION ---")

df["calculated_total"] = (
    df["Order Item Product Price"] * df["Order Item Quantity"]
    - df["Order Item Discount"]
)

df["total_difference"] = (
    df["Order Item Total"] - df["calculated_total"]
)

print("Average difference:",
      df["total_difference"].mean())

print("Maximum absolute difference:",
      df["total_difference"].abs().max())

print("Records with difference above 0.01:",
      (df["total_difference"].abs() > 0.01).sum())


# INSPECT FINANCIAL MISMATCHES

mismatches = df[
    df["total_difference"].abs() > 0.01
]

print("\n--- FINANCIAL MISMATCH EXAMPLES ---")

print(
    mismatches[
        [
            "Order Item Product Price",
            "Order Item Quantity",
            "Order Item Discount",
            "Order Item Total",
            "calculated_total",
            "total_difference"
        ]
    ].head(10)
)


# CHECK DISCOUNT CALCULATION

mismatches["expected_discount"] = (
    mismatches["Order Item Product Price"]
    * mismatches["Order Item Quantity"]
    * mismatches["Order Item Discount Rate"]
)

print("\n--- DISCOUNT VALIDATION ---")

print(
    mismatches[
        [
            "Order Item Discount",
            "Order Item Discount Rate",
            "expected_discount"
        ]
    ].head(10)
)