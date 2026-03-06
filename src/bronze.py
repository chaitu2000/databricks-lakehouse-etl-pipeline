from pyspark.sql import DataFrame, SparkSession


def load_bronze_data(spark: SparkSession, input_path: str) -> DataFrame:
    return (
        spark.read
        .option("header", True)
        .option("inferSchema", True)
        .csv(input_path)
    )
