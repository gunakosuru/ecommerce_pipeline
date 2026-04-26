from utils.config_loader import load_config




def load_to_sqlserver(df,envrn):
    config = load_config()

    sql_cfg = config[envrn]
    url = f"jdbc:sqlserver://{sql_cfg['server']}:{sql_cfg['port']};databaseName={sql_cfg['database']};encrypt={str(sql_cfg['encrypt']).lower()};trustServerCertificate={str(sql_cfg['trustServerCertificate']).lower()}"

    properties = {
    "user": sql_cfg["user"],
    "password": sql_cfg["password"],
    "driver": "com.microsoft.sqlserver.jdbc.SQLServerDriver"
    }

    df.write \
        .format("jdbc") \
        .mode("append") \
        .option("url", url) \
        .option("dbtable", "fact_sales") \
        .option("user", properties["user"]) \
        .option("password", properties["password"]) \
        .option("driver", properties["driver"]) \
        .save()