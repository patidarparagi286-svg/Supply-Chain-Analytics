import pandas as pd
import sqlite3
import os

# Load cleaned dataset
df = pd.read_csv("data/processed/cleaned_supply_chain.csv")

# Create database directory
os.makedirs("database", exist_ok=True)

# Connect to SQLite database
conn = sqlite3.connect("database/supply_chain.db")

# Store data in SQLite table
df.to_sql(
    "supply_chain",
    conn,
    if_exists="replace",
    index=False
)

print("Data successfully loaded into SQLite!")
print("Total records:", len(df))

conn.close()