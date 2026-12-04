
import pandas as pd
import sqlite3
import os

# Locate the main project folder
BASE_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

# Locate cleaned CSV
csv_path = os.path.join(
    BASE_DIR,
    "data",
    "cleaned_student_performance.csv"
)

# Database location
db_path = os.path.join(
    BASE_DIR,
    "data",
    "school_analytics.db"
)

# Load student data
df = pd.read_csv(csv_path)

# Connect to SQLite
connection = sqlite3.connect(db_path)

# Import data into database
df.to_sql(
    "student_performance",
    connection,
    if_exists="replace",
    index=False
)

connection.commit()

print("Database created successfully!")
print("Total records imported:", len(df))

# Verify database
result = pd.read_sql_query(
    "SELECT * FROM student_performance LIMIT 5",
    connection
)

print("\nFirst five database records:")
print(result)

connection.close()

print("\nDatabase connection closed.")
