
# Databricks notebook source
# COMMAND ----------
# MAGIC %md
# MAGIC # Silver Transform — Clean & Conform (Olist)

# COMMAND ----------
from pyspark.sql.functions import col, to_timestamp, to_date, trim, upper
from pyspark.sql import functions as F

def cast_double(df, cols):
    for c in cols:
        df = df.withColumn(c, col(c).cast("double"))
    return df

b_orders      = spark.table("b_orders_raw")
b_items       = spark.table("b_order_items_raw")
b_customers   = spark.table("b_customers_raw")
b_products    = spark.table("b_products_raw")
b_payments    = spark.table("b_payments_raw")

s_orders = (b_orders
    .withColumn("order_timestamp", to_timestamp(col("order_purchase_timestamp")))
    .withColumn("order_date", to_date(col("order_timestamp")))
    .dropDuplicates(["order_id"]))

s_order_items = (b_items
    .transform(lambda df: cast_double(df, ["price","freight_value"]))
    .dropna(subset=["order_id","product_id","price"]))

s_products = (b_products
    .withColumn("product_category_name", upper(trim(col("product_category_name")))))

s_customers = b_customers.dropDuplicates(["customer_id"])

s_payments = (b_payments
    .transform(lambda df: cast_double(df, ["payment_value"])))

s_orders.write.mode("overwrite").saveAsTable("s_orders")
s_order_items.write.mode("overwrite").saveAsTable("s_order_items")
s_products.write.mode("overwrite").saveAsTable("s_products")
s_customers.write.mode("overwrite").saveAsTable("s_customers")
s_payments.write.mode("overwrite").saveAsTable("s_payments")

# Calendar dimension
spark.sql("""
CREATE OR REPLACE TABLE s_calendar AS
WITH d AS (
  SELECT sequence(to_date('2016-01-01'), to_date('2021-12-31'), interval 1 day) AS dts
)
SELECT d AS date,
       year(d) AS year,
       month(d) AS month,
       day(d) AS day,
       date_format(d,'yyyy-MM') AS ym,
       weekofyear(d) AS week
FROM (SELECT explode(dts) AS d FROM d);
""")
