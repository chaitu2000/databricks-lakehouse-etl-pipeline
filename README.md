# Databricks Lakehouse ETL Pipeline

A recruiter-friendly data engineering project that demonstrates **Bronze / Silver / Gold** data modeling using **PySpark**.

## Why this project matters
This project shows:
- ETL pipeline design
- data cleaning and validation
- medallion architecture thinking
- analytics-ready data generation

## Architecture

```text
Raw CSV Files
    ↓
Bronze Layer (raw ingestion)
    ↓
Silver Layer (cleaned, standardized data)
    ↓
Gold Layer (business metrics / analytics tables)
```

## Tech Stack
- Python
- PySpark
- Spark SQL
- Parquet

## Folder Structure
```text
databricks-lakehouse-etl-pipeline/
├── data/
│   └── raw_sales.csv
├── docs/
│   └── demo_script.md
├── output/
├── src/
│   ├── bronze.py
│   ├── silver.py
│   ├── gold.py
│   └── main.py
├── requirements.txt
└── README.md
```

## How to run

```bash
pip install -r requirements.txt
python src/main.py
```

## Output
The pipeline writes Bronze, Silver, and Gold datasets into the `output/` folder as Parquet.

## Example analytics
- Revenue by region
- Revenue by category
- Top products by sales

## Future improvements
- Add Delta Lake table support
- Add unit tests
- Add data quality metrics dashboard
- Deploy on Databricks with Workflows

## Demo video
Have to work on it have the working model.

## Overview of the Project
- Built a PySpark-based ETL pipeline using Bronze, Silver, and Gold architecture to transform raw sales data into analytics-ready datasets.
- Implemented data validation, schema standardization, and revenue aggregation logic to support reporting and business insights.
- Designed project structure similar to a Databricks lakehouse workflow using modular ingestion, transformation, and analytics layers.

## Architecture

This project implements the **Medallion Architecture** used in modern data engineering platforms.

- **Bronze Layer** – Raw ingested data
- **Silver Layer** – Cleaned and validated data
- **Gold Layer** – Aggregated analytics datasets

![Architecture](docs/architecture.png)


## Example Output

![Output](docs/output.png)

## Output Files

The pipeline generates the following output files:

- `output/bronze/bronze.csv`
- `output/silver/silver.csv`
- `output/gold/gold.csv`

These represent the Bronze, Silver, and Gold layers of the ETL pipeline.
