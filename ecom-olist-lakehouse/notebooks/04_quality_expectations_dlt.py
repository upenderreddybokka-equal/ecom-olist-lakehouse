
# Databricks notebook source
# DLT pipeline example with simple expectations
import dlt
from pyspark.sql.functions import col

@dlt.table(comment="Order items with expectations")
@dlt.expect("valid_price", "price >= 0")
@dlt.expect_or_drop("nonnull_keys", "order_id IS NOT NULL AND product_id IS NOT NULL")
def order_items_clean():
    return (spark.table("b_order_items_raw")
            .withColumn("price", col("price").cast("double")))
