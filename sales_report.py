# pandas for handling the csv file
import pandas as pd

# SQlite for creating and querying a local sql database
import sqlite3

# read the ecommerce sales dataset
df=pd.read_csv("ecommerce_sales.csv")

# Display the first 5 row to confirm the data loaded correctly
print(df.head())

# connect to Sqlite database file
connection = sqlite3.connect("sales_report.db")
cursor =connection.cursor()

# Store the CSV data into Sql table named "Product"
# if exists = "replace" will recreate the table each time script runs 
df.to_sql("Product",connection,if_exists='replace',index=False)

# Count total number of rows in the product table
cursor.execute("SELECT count(*) FROM product")
row_count, = cursor.fetchone()
print(f"Total rows in product table:{row_count}")

# Count how many orders belong to B2B vs non-B2B
cursor.execute("SELECT B2B,count(*) FROM product GROUP BY B2B")
rows= cursor.fetchall()
for b2b, count in rows:
    print(f"B2B = {b2b}:{count}")

# Fetch all column name in the product table 
cursor.execute("PRAGMA table_info(product)")
rows = cursor.fetchall()
for cid,name,dtype,notnull,dflt_value,pk in rows:
    print(f"Column name:{name}")


# Analysis 1: Highest selling SKUs (Top 10)
cursor.execute("""
SELECT SKU,SUM(Qty)
FROM product
WHERE Qty > 0
GROUP BY SKU
ORDER BY SUM(Qty)DESC
LIMIT 10
""")
rows = cursor.fetchall()
for sku,total_qty in rows:
    print(f"SKU={sku}:Total Quantity sold:{total_qty}")

# Analysis 2: Top 10 SKUs by Category
cursor.execute("""
SELECT Category,SKU,SUM(Qty)
FROM product
GROUP BY Category,SKU
ORDER BY SUM(Qty)DESC
LIMIT 10 
""")
rows = cursor.fetchall()
print("Top 10 SKU overall by Category:")
for category,sku,total_qty in rows:
    print(f"Category {category},SKU {sku},Total qty sold: {total_qty}")

# cities with highest total orders

# Note: Column name should not be in quote inside select statement
# unless the column name contain spaces or special character like hyphens:
cursor.execute("""
SELECT "ship-city",SUM(Qty) AS total_orders
FROM product
GROUP BY "ship-city"
ORDER BY total_orders DESC
LIMIT 10
""")
rows = cursor.fetchall()
print("\nTop 10 cities by total orders:")
for city, total_orders in rows:
    print(f"City:{city},total orders:{total_orders}")




               


            
               

    


