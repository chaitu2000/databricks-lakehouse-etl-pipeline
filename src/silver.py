from pyspark.sql import DataFrame
from pyspark.sql.functions import col, to_date


def transform_to_silver(df: DataFrame) -> DataFrame:
    clean_df = (
        df.dropna()
        .withColumn("quantity", col("quantity").cast("int"))
        .withColumn("price", col("price").cast("double"))
        .withColumn("order_date", to_date(col("order_date"), "yyyy-MM-dd"))
        .filter(col("quantity") > 0)
        .filter(col("price") > 0)
    )
    return clean_df