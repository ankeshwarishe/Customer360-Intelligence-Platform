from pyspark.sql.functions import (
    when,
    col,
    current_date,
    datediff
)

from src.silver.customer360_master import build_customer360


def build_customer_churn_features():

    customer360 = build_customer360()

    churn = customer360.withColumn(

        "days_since_signup",

        datediff(
            current_date(),
            col("signup_date")
        )

    ).withColumn(

        "customer_activity",

        when(
            col("total_events") >= 20,
            "High"
        ).when(
            col("total_events") >= 10,
            "Medium"
        ).otherwise(
            "Low"
        )

    ).withColumn(

        "churn_risk",

        when(
            (col("total_orders") <= 2) &
            (col("total_events") <= 5),
            "High"
        ).when(
            (col("total_orders") <= 5),
            "Medium"
        ).otherwise(
            "Low"
        )

    )

    churn.select(

        "customer_id",
        "first_name",
        "last_name",
        "total_orders",
        "total_events",
        "customer_activity",
        "churn_risk"

    ).show(20, truncate=False)

    # Comment because of Windows HADOOP issue
    # churn.write.mode("overwrite").parquet(
    #     "data/gold/customer_churn_features.parquet"
    # )

    print("\nCustomer Churn Features Created Successfully!")

    return churn


if __name__ == "__main__":
    build_customer_churn_features()