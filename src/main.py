from pyspark.sql import SparkSession
from bronze import load_bronze_data
from silver import transform_to_silver
from gold import build_gold_layer
import os


def save_df_as_csv(df, output_dir: str, file_name: str) -> None:
    os.makedirs(output_dir, exist_ok=True)
    pandas_df = df.toPandas()
    pandas_df.to_csv(os.path.join(output_dir, file_name), index=False)


def main():
    spark = (
        SparkSession.builder
        .appName("Lakehouse ETL Pipeline")
        .master("local[2]")
        .config("spark.driver.host", "127.0.0.1")
        .config("spark.driver.bindAddress", "127.0.0.1")
        .config("spark.sql.shuffle.partitions", "2")
        .getOrCreate()
    )

    spark.sparkContext.setLogLevel("ERROR")

    input_path = "data/raw_sales.csv"

    bronze_df = load_bronze_data(spark, input_path)
    silver_df = transform_to_silver(bronze_df)
    gold_df = build_gold_layer(silver_df)

    print("===== Bronze Layer =====")
    bronze_df.show(truncate=False)

    print("===== Silver Layer =====")
    silver_df.show(truncate=False)

    print("===== Gold Layer =====")
    gold_df.show(truncate=False)

    save_df_as_csv(bronze_df, "output/bronze", "bronze.csv")
    save_df_as_csv(silver_df, "output/silver", "silver.csv")
    save_df_as_csv(gold_df, "output/gold", "gold.csv")

    print("Pipeline completed successfully.")
    spark.stop()


if __name__ == "__main__":
    main()