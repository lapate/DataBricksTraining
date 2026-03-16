from pyspark import pipelines as dp
from pyspark.sql.functions import col

@dp.temporary_view
def employees_cdc_source():
    return (
        spark.readStream
             .format("cloudFiles")
             .option("cloudFiles.format", "csv")
             .option("header", True)
             .load("abfss://raw@<storage-account>.dfs.core.windows.net/cdc/")
    )

dp.create_streaming_table("cdc_employees_scd1")

dp.create_auto_cdc_flow(
    target="cdc_employees_scd1",
    source="employees_cdc_source",
    keys=["employee_id"],
    sequence_by="sequenceNum",
    apply_as_deletes=col("operation") == "DELETE",
    stored_as_scd_type=1
)
