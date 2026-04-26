import os
import sys
from spark_jobs.ingest import ingest_data
from spark_jobs.transform import transform_data
from spark_jobs.load import load_to_sqlserver
from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("ecommerce-pipeline") \
    .config("spark.jars", r"spark_jars\mssql-jdbc-13.4.0.jre11.jar") \
    .getOrCreate()

def run_pipeline(input_path,env):
    ip_path = input_path

    print("Starting ingestion...")
    df = ingest_data(spark,ip_path)

    print("Starting transformation...")
    df_transformed = transform_data(df)


    print("Loading to SQL Server...")
    load_to_sqlserver(df_transformed,env)

    print("Pipeline completed successfully!")

if __name__ == "__main__":
    input_path = sys.argv[1] if len(sys.argv) > 1 else "data/raw/sales_2026_04_14.csv"

    # Priority: CLI > ENV VAR > default
    env = (
        sys.argv[2]
        if len(sys.argv) > 2
        else os.getenv("APP_ENV", "dev")
    )

    print(f"Running in environment: {env}")

    run_pipeline(input_path, env)


