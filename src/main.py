from pathlib import Path
from pyspark.sql import SparkSession
from bronze import load_bronze_data
from silver import transform_to_silver
from gold import build_gold_layer


def main() -> None:
    spark = SparkSession.builder.appName("Lakehouse ETL Pipeline").getOrCreate()

    base_dir = Path(__file__).resolve().parent.parent
    input_path = str(base_dir / "data" / "raw_sales.csv")
    output_dir = base_dir / "output"

    bronze_df = load_bronze_data(spark, input_path)
    silver_df = transform_to_silver(bronze_df)
    gold_tables = build_gold_layer(silver_df)

    print("===== Bronze Layer =====")
    bronze_df.show(truncate=False)

    print("===== Silver Layer =====")
    silver_df.show(truncate=False)

    for name, table in gold_tables.items():
        print(f"===== Gold Table: {name} =====")
        table.show(truncate=False)
        table.write.mode("overwrite").parquet(str(output_dir / name))

    bronze_df.write.mode("overwrite").parquet(str(output_dir / "bronze"))
    silver_df.write.mode("overwrite").parquet(str(output_dir / "silver"))
    spark.stop()


if __name__ == "__main__":
    main()
