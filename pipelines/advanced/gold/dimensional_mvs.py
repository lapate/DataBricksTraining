from pyspark import pipelines as dp
from pyspark.sql.functions import sum, countDistinct

@dp.table(name="lakeflow_lab.gold.mv_dim_customers",comment="Dim customers")
def mv_dim_customers():
    return spark.read.table("lakeflow_lab.silver.mv_customer_enriched_silver")

@dp.table(name="lakeflow_lab.gold.mv_dim_products",comment="Dim products")
def mv_dim_products():
    return spark.read.table("lakeflow_lab.silver.mv_products_silver")

@dp.table(name="lakeflow_lab.gold.mv_fact_sales_lines",  comment="Fact sales lines")
def mv_fact_sales_lines():
    return spark.read.table("lakeflow_lab.silver.mv_sales_lines_silver")

@dp.table(name="lakeflow_lab.gold.mv_daily_revenue", comment="Daily revenue")
def mv_daily_revenue():
    sales = spark.read.table("lakeflow_lab.gold.mv_fact_sales_lines")
    cust = spark.read.table("lakeflow_lab.gold.mv_dim_customers")

    enriched = sales.join(cust.select("customer_id", "country"), on="customer_id", how="left")

    return (enriched
            .groupBy("order_date", "country")
            .agg(
                sum("net_amount").alias("total_revenue"),
                countDistinct("order_id").alias("orders"),
                countDistinct("customer_id").alias("customers")
            )
           )
