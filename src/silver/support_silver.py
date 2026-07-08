from pyspark.sql import DataFrame
from pyspark.sql.functions import (
    col,
    year,
    month,
    dayofmonth,
    when,
    lit
)


def transform_support(df: DataFrame) -> DataFrame:

    df = df.withColumn(
        "ticket_year",
        year(col("ticket_created"))
    )

    df = df.withColumn(
        "ticket_month",
        month(col("ticket_created"))
    )

    df = df.withColumn(
        "ticket_day",
        dayofmonth(col("ticket_created"))
    )

    df = df.withColumn(
        "is_resolved",
        when(
            col("ticket_resolved").isNotNull(),
            lit(True)
        ).otherwise(lit(False))
    )

    df = df.withColumn(
        "high_resolution_time",
        when(
            col("resolution_time_hours") > 24,
            lit(True)
        ).otherwise(lit(False))
    )

    return df