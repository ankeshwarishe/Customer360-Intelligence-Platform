from pyspark.sql import DataFrame
from pyspark.sql.functions import (
    col,
    year,
    month,
    dayofmonth,
    when,
    lit
)


def transform_orders(df: DataFrame) -> DataFrame:

    df = df.withColumn(
        "order_year",
        year(col("order_date"))
    )

    df = df.withColumn(
        "order_month",
        month(col("order_date"))
    )

    df = df.withColumn(
        "order_day",
        dayofmonth(col("order_date"))
    )

    df = df.withColumn(
        "total_order_value",
        col("order_amount") * col("quantity")
    )

    df = df.withColumn(
        "is_completed",
        when(
            col("status") == "Success",
            lit(True)
        ).otherwise(lit(False))
    )

    return df