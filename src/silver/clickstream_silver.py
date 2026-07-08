from pyspark.sql import DataFrame
from pyspark.sql.functions import (
    col,
    year,
    month,
    dayofmonth,
    hour,
    when,
    lit
)


def transform_clickstream(df: DataFrame) -> DataFrame:

    df = df.withColumn(
        "event_year",
        year(col("timestamp"))
    )

    df = df.withColumn(
        "event_month",
        month(col("timestamp"))
    )

    df = df.withColumn(
        "event_day",
        dayofmonth(col("timestamp"))
    )

    df = df.withColumn(
        "event_hour",
        hour(col("timestamp"))
    )

    df = df.withColumn(
        "is_logged_in",
        when(
            col("customer_id").isNotNull(),
            lit(True)
        ).otherwise(lit(False))
    )

    df = df.withColumn(
        "has_page_url",
        when(
            col("page_url").isNotNull(),
            lit(True)
        ).otherwise(lit(False))
    )

    return df