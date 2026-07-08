from pyspark.sql import DataFrame
from pyspark.sql.functions import (
    current_date,
    datediff,
    year,
    month,
    dayofmonth,
    floor,
    lower,
    trim,
    col,
    when,
    lit
)


def transform_crm(df: DataFrame) -> DataFrame:

    df = df.withColumn(
        "age",
        floor(
            datediff(current_date(), col("dob")) / 365.25
        )
    )

    df = df.withColumn(
        "customer_tenure_days",
        datediff(
            current_date(),
            col("signup_date")
        )
    )

    df = df.withColumn(
        "signup_year",
        year(col("signup_date"))
    )

    df = df.withColumn(
        "signup_month",
        month(col("signup_date"))
    )

    df = df.withColumn(
        "signup_day",
        dayofmonth(col("signup_date"))
    )

    df = df.withColumn(
        "is_email_available",
        when(
            col("email").isNotNull(),
            lit(True)
        ).otherwise(lit(False))
    )

    df = df.withColumn(
        "source",
        lower(trim(col("source")))
    )

    return df