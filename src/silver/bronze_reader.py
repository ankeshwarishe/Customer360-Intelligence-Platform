from pathlib import Path

from src.spark.spark_session import create_spark_session


def load_bronze_data():

    spark = create_spark_session()

    BASE_DIR = Path(__file__).resolve().parents[2]

    bronze_path = BASE_DIR / "data" / "bronze"

    crm = spark.read.parquet(str(bronze_path / "crm_clean.parquet"))

    orders = spark.read.parquet(str(bronze_path / "orders_clean.parquet"))

    support = spark.read.parquet(str(bronze_path / "support_clean.parquet"))

    clickstream = spark.read.parquet(str(bronze_path / "clickstream_clean.parquet"))

    product = spark.read.parquet(str(bronze_path / "product_clean.parquet"))

    return spark, crm, orders, support, clickstream, product