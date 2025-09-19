
# Databricks notebook source
# RFM Segmentation with MLflow — optional
import mlflow
from pyspark.ml.feature import VectorAssembler
from pyspark.ml.clustering import KMeans

rfm = spark.table("g_customer_360").fillna(0)
va = VectorAssembler(inputCols=["recency_days","frequency","monetary"], outputCol="features")
data = va.transform(rfm)

mlflow.set_experiment("/Shared/ecom-rfm")
with mlflow.start_run():
    km = KMeans(k=4, seed=42).fit(data)
    mlflow.log_param("k", 4)
    mlflow.log_metric("wsse", km.summary.trainingCost)
    mlflow.spark.log_model(km, "model")
