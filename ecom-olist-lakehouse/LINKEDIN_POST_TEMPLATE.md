
I built an **E-commerce Sales Analytics Platform** on Databricks 🛍️⚡

**Stack:** Databricks + Delta Lake + SQL + (optional) Prophet/KMeans + MLflow  
**Flow (Medallion):**
• **Bronze:** Auto Loader ingests Olist orders, items, customers, products, payments  
• **Silver:** Clean/typed tables (dedupes, valid prices, date normalization) + calendar dim  
• **Gold:** Analytics marts — daily sales, product performance, customer 360 (RFM)  

**Dashboards:** revenue trend, AOV, top categories, customer segments  
**Extras:** data quality expectations (DLT), optional forecasting & RFM clustering (with MLflow tracking)

This is a compact example of going from **raw → reliable → insightful**, all on the Lakehouse. If you want the repo, comment **E-COM** and I'll share.

#Databricks #DeltaLake #Lakehouse #DataEngineering #Analytics #Ecommerce #MLflow
