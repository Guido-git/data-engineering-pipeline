from pyspark.sql import SparkSession
from pyspark.sql.functions import count, round, col, date_format


def main():
    spark = SparkSession.builder \
        .appName("Olist KPI Generation") \
        .getOrCreate()

    fact_orders = spark.read.parquet("data/processed/fact_orders")

    # KPI 1: ordini per stato
    orders_by_state = fact_orders.groupBy("customer_state") \
        .agg(count("order_id").alias("total_orders")) \
        .orderBy(col("total_orders").desc())

    orders_by_state.show(10)

    orders_by_state.write.mode("overwrite") \
        .parquet("data/kpi/orders_by_state.parquet")

    # KPI 2: ordini per mese
    orders_by_month = fact_orders.withColumn(
        "order_month",
        date_format(col("order_date"), "yyyy-MM")
    ).groupBy("order_month") \
     .agg(count("order_id").alias("total_orders")) \
     .orderBy("order_month")

    orders_by_month.show(10)

    orders_by_month.write.mode("overwrite") \
        .parquet("data/kpi/orders_by_month.parquet")

    # KPI 3: distribuzione status ordini
    total_orders = fact_orders.count()

    order_status_distribution = fact_orders.groupBy("order_status") \
        .agg(count("order_id").alias("total_orders")) \
        .withColumn(
            "percentage",
            round((col("total_orders") / total_orders) * 100, 2)
        ) \
        .orderBy(col("total_orders").desc())

    order_status_distribution.show()

    order_status_distribution.write.mode("overwrite") \
        .parquet("data/kpi/order_status_distribution.parquet")

    spark.stop()


if __name__ == "__main__":
    main()
