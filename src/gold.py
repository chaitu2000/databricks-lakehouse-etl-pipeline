from pyspark.sql import DataFrame
from pyspark.sql.functions import col, sum as spark_sum


def build_gold_layer(df: DataFrame):
    revenue_df = df.withColumn("revenue", col("quantity") * col("price"))

    gold_df = (
        revenue_df.groupBy("region", "category")
        .agg(spark_sum("revenue").alias("total_revenue"))
        .orderBy("region", "category")
    )

    return gold_df