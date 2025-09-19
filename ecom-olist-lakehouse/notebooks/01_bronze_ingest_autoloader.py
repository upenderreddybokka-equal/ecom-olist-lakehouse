
# Databricks notebook source
# COMMAND ----------
# MAGIC %md
# MAGIC # Bronze Ingest — Auto Loader (Olist)
# MAGIC Configure ingestion for Olist CSVs into Delta bronze tables.

# COMMAND ----------
from pyspark.sql.functions import input_file_name
import yaml

# Set your catalog & schema if using Unity Catalog (optional)
CATALOG = dbutils.widgets.get("catalog") if "catalog" in dbutils.widgets.getArgumentNames() else ""
SCHEMA  = dbutils.widgets.get("schema")  if "schema"  in dbutils.widgets.getArgumentNames() else ""

if CATALOG:
    spark.sql(f"CREATE CATALOG IF NOT EXISTS {CATALOG}")
    spark.sql(f"USE CATALOG {CATALOG}")
if SCHEMA:
    spark.sql(f"CREATE SCHEMA IF NOT EXISTS {SCHEMA}")
    spark.sql(f"USE {SCHEMA}")

# Load config
config_path = "/Workspace/Repos/resources/sample_config.yaml"  # update if needed
# Fallback to local path if running outside repos
try:
    cfg_text = dbutils.fs.head("file:" + config_path, 100000)
except Exception:
    cfg_text = """catalog: demo
schema: ecom_olist
paths: {raw_base: /mnt/olist/raw, checkpoints_base: /mnt/olist/chk}
tables: {bronze: {orders: b_orders_raw, order_items: b_order_items_raw, customers: b_customers_raw, products: b_products_raw, payments: b_payments_raw}}"""
cfg = yaml.safe_load(cfg_text)

raw_base = cfg["paths"]["raw_base"]
chk_base = cfg["paths"]["checkpoints_base"]
bronze   = cfg["tables"]["bronze"]

def ingest_csv_to_delta(folder_name, table_name):
    stream = (spark.readStream
              .format("cloudFiles")
              .option("cloudFiles.format","csv")
              .option("header","true")
              .load(f"{raw_base}/{folder_name}/"))
    (stream.withColumn("source_file", input_file_name())
           .writeStream.format("delta")
           .option("checkpointLocation", f"{chk_base}/{folder_name}")
           .trigger(availableNow=True)
           .outputMode("append")
           .table(table_name))

# Provide these subfolders in your raw bucket: orders, order_items, customers, products, payments
ingest_csv_to_delta("orders",      bronze["orders"])
ingest_csv_to_delta("order_items", bronze["order_items"])
ingest_csv_to_delta("customers",   bronze["customers"])
ingest_csv_to_delta("products",    bronze["products"])
ingest_csv_to_delta("payments",    bronze["payments"])
