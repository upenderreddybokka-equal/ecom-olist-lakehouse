
# E-commerce Sales Analytics Platform (Olist) — Databricks Lakehouse

This repo is a **ready-to-run** project that demonstrates a full **Medallion (Bronze → Silver → Gold)** pipeline on Databricks using the public **Olist e-commerce dataset** (orders, items, payments, customers, products, sellers, reviews). It includes ETL notebooks, gold marts, optional DLT & ML, and a LinkedIn post template.

## Quick start
1) Import this repo into **Databricks Repos** (or upload the ZIP).  
2) Create/attach a cluster (DBR 14+ recommended).  
3) Set a catalog & schema (Unity Catalog) or use `hive_metastore`.  
4) Run notebooks in order:
   - `notebooks/01_bronze_ingest_autoloader.py`
   - `notebooks/02_silver_transform_clean.py`
   - `notebooks/03_gold_marts.sql`
   - Optional:
     - `notebooks/04_quality_expectations_dlt.py`
     - `notebooks/05_ml_forecast_prophet.py`
     - `notebooks/06_ml_rfm_segmentation.py`

### Data
Point `raw_base` to where you place the Olist CSVs, e.g. `/mnt/olist/raw/`.  
If you don't have the dataset yet, download the Olist CSVs (Kaggle/Olist public mirror), upload to cloud storage, and mount or reference the path.

### Schemas/Tables
- Bronze: `b_orders_raw`, `b_order_items_raw`, `b_customers_raw`, `b_products_raw`, `b_payments_raw`
- Silver: `s_orders`, `s_order_items`, `s_customers`, `s_products`, `s_payments`, `s_calendar`
- Gold: `g_daily_sales`, `g_product_perf`, `g_customer_360`, `g_geo_sales` (if geo available)

### Dashboards
Create a Databricks SQL Warehouse and add tiles from queries in `03_gold_marts.sql` notes.

### Jobs
See `jobs/pipeline_job.json` for a sample Databricks Jobs definition.

### License
MIT
