import dlt
from pyspark.sql.functions import col, to_date

@dlt.table(name="orders_silver", comment="Cleansed orders")
@dlt.expect("valid_order_id", "order_id IS NOT NULL")
@dlt.expect_or_drop("positive_amount", "order_amount > 0")
def orders_silver():
    return (dlt.read("orders_bronze")
            .withColumn("order_amount", col("order_amount").cast("double"))
            .withColumn("order_date", to_date(col("order_date"))))
