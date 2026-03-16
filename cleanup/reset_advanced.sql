DROP TABLE IF EXISTS lakeflow_lab.gold.mv_daily_revenue;
DROP TABLE IF EXISTS lakeflow_lab.gold.mv_fact_sales_lines;
DROP TABLE IF EXISTS lakeflow_lab.gold.mv_dim_customers;
DROP TABLE IF EXISTS lakeflow_lab.gold.mv_dim_products;

DROP TABLE IF EXISTS lakeflow_lab.silver.mv_sales_lines_silver;
DROP TABLE IF EXISTS lakeflow_lab.silver.mv_customer_enriched_silver;
DROP TABLE IF EXISTS lakeflow_lab.silver.mv_order_items_silver;
DROP TABLE IF EXISTS lakeflow_lab.silver.mv_orders_silver;
DROP TABLE IF EXISTS lakeflow_lab.silver.mv_products_silver;
DROP TABLE IF EXISTS lakeflow_lab.silver.mv_customers_silver;

DROP TABLE IF EXISTS lakeflow_lab.bronze.mv_customer_location_landing;
DROP TABLE IF EXISTS lakeflow_lab.bronze.mv_order_items_landing;
DROP TABLE IF EXISTS lakeflow_lab.bronze.mv_orders_landing;
DROP TABLE IF EXISTS lakeflow_lab.bronze.mv_products_landing;
DROP TABLE IF EXISTS lakeflow_lab.bronze.mv_customers_landing;



