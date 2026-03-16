import dlt
from pyspark.sql.functions import sum

@dlt.table(name="daily_revenue_gold", comment="Daily revenue totals")
def daily_revenue_gold():
    return dlt.read("orders_silver").groupBy("order_date").agg(sum("order_amount").alias("total_revenue"))
