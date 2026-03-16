from pyspark import pipelines as dp

BASE_PATH = "abfss://raw@<storage-account>.dfs.core.windows.net/advanced/"

@dp.materialized_view(name="lakeflow_lab.bronze.mv_customers_landing",comment="Landing customers")
@dp.expect("customer_id_not_null", "customer_id IS NOT NULL")
def mv_customers_landing():
    return spark.read.option("header", True).csv(BASE_PATH + "customers.csv")

@dp.materialized_view(name="lakeflow_lab.bronze.mv_products_landing",comment="Landing products")
@dp.expect("product_id_not_null", "product_id IS NOT NULL")
def mv_products_landing():
    return spark.read.option("header", True).csv(BASE_PATH + "products.csv")

@dp.materialized_view(name="lakeflow_lab.bronze.mv_orders_landing",comment="Landing orders")
@dp.expect("order_id_not_null", "order_id IS NOT NULL")
@dp.expect("order_date_not_null", "order_date IS NOT NULL")
def mv_orders_landing():
    return spark.read.option("header", True).csv(BASE_PATH + "orders.csv")

@dp.materialized_view(name="lakeflow_lab.bronze.mv_order_items_landing",comment="Landing order items")
@dp.expect_all_or_drop({
  "qty_positive": "quantity > 0",
  "discount_range": "discount >= 0 AND discount <= 1"
})
def mv_order_items_landing():
    return spark.read.option("header", True).csv(BASE_PATH + "order_items.csv")

@dp.materialized_view(name="lakeflow_lab.bronze.mv_customer_location_landing",comment="Landing customer location")
@dp.expect("customer_id_not_null", "customer_id IS NOT NULL")
def mv_customer_location_landing():
    return spark.read.option("header", True).csv(BASE_PATH + "customer_location.csv")
