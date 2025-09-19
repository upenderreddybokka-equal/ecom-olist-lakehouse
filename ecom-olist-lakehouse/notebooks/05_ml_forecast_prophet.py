
# Databricks notebook source
# Sales forecasting per category (Prophet) — optional
from pyspark.sql.functions import col
from prophet import Prophet
import pandas as pd

df = (spark.sql("""
  SELECT c.ym, p.product_category_name AS category, SUM(i.price) AS revenue
  FROM s_order_items i
  JOIN s_orders o USING(order_id)
  JOIN s_products p USING(product_id)
  JOIN s_calendar c ON c.date = o.order_date
  GROUP BY c.ym, p.product_category_name
""").toPandas())

cat = "ELECTRONICS"
sub = df[df["category"]==cat][["ym","revenue"]].dropna()
sub["ds"] = pd.to_datetime(sub["ym"] + "-01")
sub = sub.rename(columns={"revenue":"y"})[["ds","y"]]

m = Prophet()
m.fit(sub)
future = m.make_future_dataframe(periods=90)
fcst = m.predict(future)
# Save forecast back to Delta if desired:
# spark.createDataFrame(fcst).write.mode("overwrite").saveAsTable("g_forecast_example")
