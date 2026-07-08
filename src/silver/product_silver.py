from pyspark.sql import DataFrame
from pyspark.sql.functions import (
    col,
    when,
    lit,
    upper
)


def transform_product(df: DataFrame) -> DataFrame:

    df = df.withColumn(
        "category",
        upper(col("category"))
    )

    df = df.withColumn(
        "is_price_available",
        when(
            col("price").isNotNull(),
            lit(True)
        ).otherwise(lit(False))
    )

    df = df.withColumn(
        "price_category",
        when(col("price") < 5000, "Budget")
        .when(col("price") < 20000, "Mid Range")
        .otherwise("Premium")
    )

    return df