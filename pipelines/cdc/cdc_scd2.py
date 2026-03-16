from pyspark import pipelines as dp
from pyspark.sql.functions import col
from pyspark.sql.types import StructType, StructField, StringType

@dp.temporary_view
def employees_cdc_source():
    return (
        spark.readStream
             .format("cloudFiles")
             .option("cloudFiles.format", "csv")
             .option("header", True)
             .load("abfss://raw@<storage-account>.dfs.core.windows.net/cdc/")
    )

# Schema includes __START_AT and __END_AT for SCD2
scd2_schema = StructType([
    StructField("employee_id", StringType(), True),
    StructField("name", StringType(), True),
    StructField("dept", StringType(), True),
    StructField("country", StringType(), True),
    StructField("operation", StringType(), True),
    StructField("sequenceNum", StringType(), True),
    StructField("__START_AT", StringType(), True),
    StructField("__END_AT", StringType(), True),
    StructField("_rescued_data", StringType(), True)
])

dp.create_streaming_table("cdc_employees_scd2", schema=scd2_schema)

dp.create_auto_cdc_flow(
    target="cdc_employees_scd2",
    source="employees_cdc_source",
    keys=["employee_id"],
    sequence_by="sequenceNum",
    apply_as_deletes=col("operation") == "DELETE",
    stored_as_scd_type=2
)


