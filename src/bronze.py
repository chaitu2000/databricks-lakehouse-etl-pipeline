from pyspark.sql import SparkSession, DataFrame


def load_bronze_data(spark: SparkSession, input_path: str) -> DataFrame:
    df = (
        spark.read
        .option("header", True)
        .option("inferSchema", True)
        .csv(input_path)
    )
    return df