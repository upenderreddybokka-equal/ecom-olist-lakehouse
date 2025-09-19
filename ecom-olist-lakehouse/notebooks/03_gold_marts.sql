
-- Databricks SQL notebook
-- Gold marts for Olist

-- Daily sales
CREATE OR REPLACE TABLE g_daily_sales AS
SELECT o.order_date,
       SUM(i.price)                 AS gross_sales,
       SUM(i.freight_value)         AS shipping,
       COUNT(DISTINCT o.order_id)   AS orders,
       COUNT(DISTINCT o.customer_id) AS customers,
       ROUND( SUM(i.price) / NULLIF(COUNT(DISTINCT o.order_id),0), 2) AS AOV
FROM s_order_items i
JOIN s_orders o USING(order_id)
GROUP BY o.order_date;

-- Product performance
CREATE OR REPLACE TABLE g_product_perf AS
SELECT i.product_id,
       FIRST(p.product_category_name) AS category,
       SUM(i.price)                   AS revenue,
       COUNT(*)                       AS units,
       COUNT(DISTINCT i.order_id)     AS orders,
       ROUND(SUM(i.price)/NULLIF(COUNT(*),0),2) AS avg_selling_price
FROM s_order_items i
LEFT JOIN s_products p USING(product_id)
GROUP BY i.product_id;

-- Customer 360 (RFM base)
CREATE OR REPLACE TABLE g_customer_360 AS
WITH base AS (
  SELECT o.customer_id,
         MAX(o.order_date) AS last_purchase,
         COUNT(DISTINCT o.order_id) AS frequency,
         SUM(i.price) AS monetary
  FROM s_orders o JOIN s_order_items i USING(order_id)
  GROUP BY o.customer_id
)
SELECT customer_id,
       datediff(current_date(), last_purchase) AS recency_days,
       frequency,
       monetary
FROM base;

-- Handy BI queries (paste into dashboard panels)
-- 1) KPIs (last 30 days)
-- SELECT SUM(orders) AS orders, ROUND(SUM(gross_sales),2) AS revenue, ROUND(SUM(gross_sales)/NULLIF(SUM(orders),0),2) AS AOV
-- FROM g_daily_sales
-- WHERE order_date >= date_sub(current_date(), 30);

-- 2) Revenue trend
-- SELECT order_date, gross_sales FROM g_daily_sales ORDER BY order_date;

-- 3) Top categories
-- SELECT category, SUM(revenue) AS revenue FROM g_product_perf GROUP BY category ORDER BY revenue DESC LIMIT 10;

-- 4) Customer segments
-- SELECT
--   CASE WHEN recency_days <= 30 THEN 'Recent' WHEN recency_days <= 90 THEN 'Warm' ELSE 'Cold' END AS recency_bucket,
--   CASE WHEN frequency >= 5 THEN 'Loyal' WHEN frequency >= 2 THEN 'Repeat' ELSE 'New' END AS frequency_bucket,
--   COUNT(*) AS customers
-- FROM g_customer_360
-- GROUP BY 1,2 ORDER BY 1,2;
