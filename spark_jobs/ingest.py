def ingest_data(spark,input_path):
    df = spark.read.csv(input_path, header=True, inferSchema=True )
    
    return df

#schema='order_id int, product_id int, customer_id int, price float, quantity int, timestamp timestamp, total_amount float, date date'