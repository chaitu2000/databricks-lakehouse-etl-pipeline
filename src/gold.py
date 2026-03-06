from pyspark.sql import DataFrame
from pyspark.sql.functions import col, sum as spark_sum, desc


def build_gold_layer(df: DataFrame) -> dict[str, DataFrame]:
    revenue_df = df.withColumn("revenue", col("quantity") * col("price"))

    revenue_by_region = (
        revenue_df.groupBy("region")
                  .agg(spark_sum("revenue").alias("total_revenue"))
                  .orderBy(desc("total_revenue"))
    )

    revenue_by_category = (
        revenue_df.groupBy("category")
                  .agg(spark_sum("revenue").alias("total_revenue"))
                  .orderBy(desc("total_revenue"))
    )

    top_products = (
        revenue_df.groupBy("product")
                  .agg(spark_sum("revenue").alias("total_revenue"))
                  .orderBy(desc("total_revenue"))
    )

    return {
        "revenue_by_region": revenue_by_region,
        "revenue_by_category": revenue_by_category,
        "top_products": top_products,
    }
