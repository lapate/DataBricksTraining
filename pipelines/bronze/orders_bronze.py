import dlt

RAW_ORDERS_PATH = "abfss://raw@<storage-account>.dfs.core.windows.net/orders/"

@dlt.table(name="orders_bronze", comment="Raw orders as-is")
def orders_bronze():
    return spark.read.option("header", "true").option("inferSchema", "true").csv(RAW_ORDERS_PATH)
