import pandas as pd
import os

# Load original dataset
file_path = "data/raw/DataCoSupplyChainDataset.csv"

df = pd.read_csv(
    file_path,
    encoding="latin1",
    low_memory=False
)

print("Original dataset shape:", df.shape)

# Select relevant columns for analysis
selected_columns = [
    "Order Id",
    "Order Item Id",
    "order date (DateOrders)",
    "shipping date (DateOrders)",
    "Days for shipping (real)",
    "Days for shipment (scheduled)",
    "Delivery Status",
    "Shipping Mode",
    "Market",
    "Order Region",
    "Order Country",
    "Order State",
    "Order City",
    "Order Status",
    "Category Name",
    "Department Name",
    "Order Item Discount",
    "Order Item Discount Rate",
    "Order Item Product Price",
    "Order Item Quantity",
    "Order Item Total"
]

df = df[selected_columns]

print("Selected dataset shape:", df.shape)
print("\nSelected columns:")
print(df.columns.tolist())

# Check missing values
print("\n--- Missing Values ---")
print(df.isnull().sum())

print("\nTotal missing values:", df.isnull().sum().sum())

# Convert date columns to datetime
date_columns = [
    "order date (DateOrders)",
    "shipping date (DateOrders)"
]

for column in date_columns:
    df[column] = pd.to_datetime(df[column], errors="coerce")

print("\n--- Date Column Data Types ---")
print(df[date_columns].dtypes)

print("\n--- Date Conversion Check ---")
print(df[date_columns].isnull().sum())


# Calculate shipping delay
df["Shipping Delay"] = (
    df["Days for shipping (real)"]
    - df["Days for shipment (scheduled)"]
)

print("\n--- Shipping Delay Analysis ---")
print(df["Shipping Delay"].describe())

print("\n--- Shipping Delay Distribution ---")
print(df["Shipping Delay"].value_counts().sort_index())

# Create delivery performance category
df["Delivery Performance"] = "Canceled"

valid_shipments = df["Delivery Status"] != "Shipping canceled"

df.loc[
    valid_shipments & (df["Shipping Delay"] < 0),
    "Delivery Performance"
] = "Early"

df.loc[
    valid_shipments & (df["Shipping Delay"] == 0),
    "Delivery Performance"
] = "On Time"

df.loc[
    valid_shipments & (df["Shipping Delay"] > 0),
    "Delivery Performance"
] = "Delayed"

print("\n--- Corrected Delivery Performance ---")
print(df["Delivery Performance"].value_counts())

print("\n--- Corrected Percentages ---")
print(
    df["Delivery Performance"]
    .value_counts(normalize=True)
    .mul(100)
    .round(2)
)

# Compare original and calculated delivery classifications
print("\n--- Delivery Status vs Calculated Performance ---")

print(pd.crosstab(
    df["Delivery Status"],
    df["Delivery Performance"]
))

# Create processed data directory
os.makedirs("data/processed", exist_ok=True)

# Export cleaned dataset
output_path = "data/processed/cleaned_supply_chain.csv"
df.to_csv(output_path, index=False)
print("Cleaned dataset exported successfully!")
print("Saved at:", output_path)
print("Final dataset shape:", df.shape)

# Verify exported dataset
cleaned_df = pd.read_csv(output_path)

print("\n--- Export Verification ---")
print("Shape:", cleaned_df.shape)
print("Missing values:", cleaned_df.isnull().sum().sum())
print("Duplicate Order Items:", cleaned_df["Order Item Id"].duplicated().sum())