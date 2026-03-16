from pyspark import pipelines as dp
from pyspark.sql.functions import col, to_date

@dp.materialized_view(name="lakeflow_lab.silver.mv_customers_silver",comment="Conformed customers")
@dp.expect("email_contains_at", "email LIKE '%@%'")
def mv_customers_silver():
    return spark.read.table("lakeflow_lab.bronze.mv_customers_landing")

@dp.materialized_view(name="lakeflow_lab.silver.mv_products_silver",comment="Conformed products")
@dp.expect_or_drop("unit_price_positive", "unit_price > 0")
def mv_products_silver():
    df = spark.read.table("lakeflow_lab.bronze.mv_products_landing")
    return df.withColumn("unit_price", col("unit_price").cast("double"))

@dp.materialized_view(name="lakeflow_lab.silver.mv_orders_silver",comment="Conformed orders")
def mv_orders_silver():
    df = spark.read.table("lakeflow_lab.bronze.mv_orders_landing")
    return df.withColumn("order_date", to_date(col("order_date")))

@dp.materialized_view(name="lakeflow_lab.silver.mv_order_items_silver",comment="Conformed order items")
@dp.expect_all_or_drop({
  "qty_positive": "quantity > 0",
  "discount_range": "discount >= 0 AND discount <= 1"
})
def mv_order_items_silver():
    df = spark.read.table("lakeflow_lab.bronze.mv_order_items_landing")
    return (df
            .withColumn("line_id", col("line_id").cast("int"))
            .withColumn("quantity", col("quantity").cast("int"))
            .withColumn("discount", col("discount").cast("double"))
           )

@dp.materialized_view(name="lakeflow_lab.silver.mv_customer_enriched_silver",comment="Customer enrichment")
def mv_customer_enriched_silver():
    c = spark.read.table("lakeflow_lab.silver.mv_customers_silver")
    loc = spark.read.table("lakeflow_lab.bronze.mv_customer_location_landing")
    return c.join(loc, on="customer_id", how="left")

@dp.materialized_view(name="lakeflow_lab.silver.mv_sales_lines_silver",comment="Sales lines")
@dp.expect_or_drop("net_amount_non_negative", "net_amount >= 0")
def mv_sales_lines_silver():
    o = spark.read.table("lakeflow_lab.silver.mv_orders_silver")
    i = spark.read.table("lakeflow_lab.silver.mv_order_items_silver")
    p = spark.read.table("lakeflow_lab.silver.mv_products_silver")

    lines = o.join(i, on="order_id").join(p, on="product_id")

    gross = col("quantity") * col("unit_price")
    net = gross * (1 - col("discount"))

    return (lines
            .withColumn("gross_amount", gross)
            .withColumn("net_amount", net)
           )
