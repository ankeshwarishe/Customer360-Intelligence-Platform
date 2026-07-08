from pyspark.sql.functions import (
    col,
    round
)

from src.silver.customer360_master import build_customer360


def build_customer_lifetime_value():

    customer360 = build_customer360()

    clv = customer360.withColumn(

        "customer_lifetime_value",

        round(
            col("average_order_value") *
            col("total_orders"),
            2
        )

    )

    clv.select(

        "customer_id",
        "first_name",
        "last_name",
        "total_orders",
        "average_order_value",
        "customer_lifetime_value"

    ).show(20, truncate=False)

    # Comment because of Windows HADOOP_HOME issue
    # clv.write.mode("overwrite").parquet(
    #     "data/gold/customer_lifetime_value.parquet"
    # )

    print("\nCustomer Lifetime Value Created Successfully!")

    return clv


if __name__ == "__main__":
    build_customer_lifetime_value()