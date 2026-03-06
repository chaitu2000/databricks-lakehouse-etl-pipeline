from pyspark.sql import DataFrame
from pyspark.sql.functions import col, to_date, trim, upper


def transform_to_silver(df: DataFrame) -> DataFrame:
    return (
        df.dropna()
          .withColumn("product", trim(col("product")))
          .withColumn("category", trim(col("category")))
          .withColumn("region", upper(trim(col("region"))))
          .withColumn("quantity", col("quantity").cast("int"))
          .withColumn("price", col("price").cast("double"))
          .withColumn("order_date", to_date(col("order_date"), "yyyy-MM-dd"))
          .filter(col("quantity") > 0)
          .filter(col("price") > 0)
    )
