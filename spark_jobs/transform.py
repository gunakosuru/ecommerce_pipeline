from pyspark.sql.functions import col, to_date

def transform_data(df):
    # Remove duplicates
    df = df.dropDuplicates()

    # Handle nulls
    df = df.dropna()

    # Create total_amount column
    df = df.withColumn("total_amount", col("price") * col("quantity"))

    # Convert timestamp to date
    df = df.withColumn("date", to_date(col("timestamp")))

    return df