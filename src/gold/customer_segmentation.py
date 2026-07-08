from pyspark.sql.functions import (
    when,
    col
)

from src.silver.customer360_master import build_customer360


def build_customer_segmentation():

    customer360 = build_customer360()

    segmented = customer360.withColumn(

        "customer_segment",

        when(
            col("total_spent") >= 1000000,
            "VIP"
        )

        .when(
            col("total_spent") >= 500000,
            "Premium"
        )

        .when(
            col("total_spent") >= 100000,
            "Regular"
        )

        .otherwise(
            "New"
        )

    )

    segmented.select(

        "customer_id",
        "first_name",
        "last_name",
        "total_spent",
        "customer_segment"

    ).show(20, truncate=False)

    # Commented because of HADOOP_HOME issue
    # segmented.write.mode("overwrite").parquet(
    #     "data/gold/customer_segmentation.parquet"
    # )

    print("\nCustomer Segmentation Completed!")

    return segmented


if __name__ == "__main__":
    build_customer_segmentation()