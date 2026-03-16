from pyspark import pipelines as dp

LANDING_PATH = "abfss://raw@<storage-account>.dfs.core.windows.net/incremental/orders/"

@dp.table(comment="Orders ingested incrementally with Auto Loader (cloudFiles)")
def orders_autoloader_bronze():
    return (
        spark.readStream
             .format("cloudFiles")
             .option("cloudFiles.format", "csv")
             .option("header", True)
             .load(LANDING_PATH)
    )
