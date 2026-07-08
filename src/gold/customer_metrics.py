from pyspark.sql.functions import *

from src.silver.customer360_master import build_customer360


def build_customer_metrics():

    customer360 = build_customer360()

    metrics = customer360.agg(

        count("*").alias("total_customers"),

        sum("total_orders").alias("total_orders"),

        round(sum("total_spent"), 2).alias("total_revenue"),

        round(avg("total_spent"), 2).alias("avg_customer_value"),

        round(avg("average_order_value"), 2).alias("avg_order_value"),

        round(avg("total_tickets"), 2).alias("avg_support_tickets"),

        round(avg("total_events"), 2).alias("avg_events")

    )

    metrics.show(truncate=False)

    metrics.write.mode("overwrite").parquet(
        "data/gold/customer_metrics.parquet"
    )

    print("\nCustomer Metrics Created Successfully!")

    return metrics


if __name__ == "__main__":
    build_customer_metrics()