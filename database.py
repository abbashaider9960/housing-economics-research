import pandas as pd
import sqlite3

# Load cleaned dataset
df = pd.read_csv("outputs/clean_housing_data.csv")

# Create database connection
conn = sqlite3.connect("outputs/housing_research.db")

# Store dataset in SQL table
df.to_sql(
    "housing",
    conn,
    if_exists="replace",
    index=False
)

print("Database created successfully!")

# Query 1: Database size
query_1 = """
SELECT COUNT(*) AS total_records,
       COUNT(DISTINCT local_authority_code) AS total_authorities
FROM housing;
"""

print("\nDatabase Summary:")
print(pd.read_sql_query(query_1, conn))


# Query 2: Cardiff housing affordability in 2025
query_2 = """
SELECT local_authority_name,
       year,
       house_price,
       annual_earnings,
       affordability_ratio
FROM housing
WHERE local_authority_name = 'Cardiff'
AND year = 2025;
"""

print("\nCardiff Housing Affordability:")
print(pd.read_sql_query(query_2, conn).to_string(index=False))


# Query 3: Most expensive areas relative to earnings
query_3 = """
SELECT local_authority_name,
       house_price,
       annual_earnings,
       affordability_ratio
FROM housing
WHERE year = 2025
AND affordability_ratio IS NOT NULL
ORDER BY affordability_ratio DESC
LIMIT 10;
"""

print("\n10 Least Affordable Local Authorities:")
print(pd.read_sql_query(query_3, conn).to_string(index=False))


# Query 4: Most affordable areas relative to earnings
query_4 = """
SELECT local_authority_name,
       house_price,
       annual_earnings,
       affordability_ratio
FROM housing
WHERE year = 2025
AND affordability_ratio IS NOT NULL
ORDER BY affordability_ratio ASC
LIMIT 10;
"""

print("\n10 Most Affordable Local Authorities:")
print(pd.read_sql_query(query_4, conn).to_string(index=False))

# Close database connection
conn.close()