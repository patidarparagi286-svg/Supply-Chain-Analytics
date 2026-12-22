import sqlite3
import pandas as pd

# Connect to database
conn = sqlite3.connect("database/supply_chain.db")

# Read all SQL queries
with open("analysis.sql", "r") as file:
    queries = file.read().split(";")

# Execute queries one by one
for i, query in enumerate(queries, start=1):

    if query.strip():
        result = pd.read_sql_query(query, conn)

        print(f"\n--- SQL Query {i} Results ---")
        print(result.to_string(index=False))

conn.close()