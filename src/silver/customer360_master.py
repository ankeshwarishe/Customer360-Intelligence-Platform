import os

from src.silver.bronze_reader import load_bronze_data

from src.silver.crm_silver import transform_crm
from src.silver.orders_silver import transform_orders
from src.silver.support_silver import transform_support
from src.silver.clickstream_silver import transform_clickstream
from src.silver.product_silver import transform_product

from pyspark.sql.functions import (
    count,
    sum,
    avg,
    first
)


def build_customer360():

    spark, crm, orders, support, clickstream, product = load_bronze_data()

    crm = transform_crm(crm)
    orders = transform_orders(orders)
    support = transform_support(support)
    clickstream = transform_clickstream(clickstream)
    product = transform_product(product)

    orders_summary = (
        orders
        .groupBy("customer_id")
        .agg(
            count("order_id").alias("total_orders"),
            sum("total_order_value").alias("total_spent"),
            avg("total_order_value").alias("average_order_value")
        )
    )

    support_summary = (
        support
        .groupBy("customer_id")
        .agg(
            count("ticket_id").alias("total_tickets"),
            avg("resolution_time_hours").alias("avg_resolution_time")
        )
    )

    clickstream_summary = (
        clickstream
        .groupBy("customer_id")
        .agg(
            count("event_id").alias("total_events"),
            first("device_id").alias("latest_device")
        )
    )

    customer360 = (
        crm
        .join(orders_summary, "customer_id", "left")
        .join(support_summary, "customer_id", "left")
        .join(clickstream_summary, "customer_id", "left")
    )

    customer360 = customer360.fillna({
        "total_orders": 0,
        "total_spent": 0,
        "average_order_value": 0,
        "total_tickets": 0,
        "avg_resolution_time": 0,
        "total_events": 0
    })

    print("=" * 70)
    print("Customer360 Master Created Successfully")
    print("=" * 70)

    print()

    print("Rows :", customer360.count())

    print()

    customer360.printSchema()

    print()

    customer360.show(10, truncate=False)

    os.makedirs(
        "data/gold",
        exist_ok=True
    )

    customer360.toPandas().to_parquet(
        "data/gold/customer360_master.parquet",
        index=False
    )

    print()

    print("Saved File")

    print("data/gold/customer360_master.parquet")

    print()

    print("Customer360 Gold Layer Created Successfully!")

    return customer360


if __name__ == "__main__":
    build_customer360()