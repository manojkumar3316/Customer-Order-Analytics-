import cx_Oracle
import pandas as pd
from sqlalchemy import create_engine

# Oracle DB connection
dsn = cx_Oracle.makedsn("hostname", 1521, service_name="orclpdb1")
conn = cx_Oracle.connect(user="hr", password="hr", dsn=dsn)

# Read data from Oracle
customers = pd.read_sql("SELECT * FROM Customers", conn)
orders = pd.read_sql("SELECT * FROM Orders", conn)

print(customers.head())
print(orders.head())

# Convert Pandas to Spark DataFrames (inside Databricks)
spark_customers = spark.createDataFrame(customers)
spark_orders = spark.createDataFrame(orders)

# Save as Delta Tables
spark_customers.write.format("delta").mode("overwrite").saveAsTable("customers")
spark_orders.write.format("delta").mode("overwrite").saveAsTable("orders")
