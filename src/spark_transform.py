from pyspark.sql import SparkSession
from pyspark.sql.functions import col, to_date

def main():

    spark = SparkSession.builder \
        .appName("Olist ETL") \
        .getOrCreate()

    # load data (da parquet o csv)
    orders = spark.read.csv(
        "data/raw/olist/olist_orders_dataset.csv",
        header=True,
        inferSchema=True
    )

    customers = spark.read.csv(
        "data/raw/olist/olist_customers_dataset.csv",
        header=True,
        inferSchema=True
    )

    # basic cleaning
    orders_clean = orders.select(
        "order_id",
        "customer_id",
        "order_status",
        to_date(col("order_purchase_timestamp")).alias("order_date")
    )

    customers_clean = customers.select(
        "customer_id",
        "customer_city",
        "customer_state"
    )

    # join (CORE DATA ENGINEERING SKILL)
    fact_orders = orders_clean.join(
        customers_clean,
        on="customer_id",
        how="left"
    )

    fact_orders.show(10)

    # write output
    fact_orders.write.mode("overwrite").parquet(
        "data/processed/fact_orders"
    )

    spark.stop()


if __name__ == "__main__":
    main()