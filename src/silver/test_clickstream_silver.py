from src.silver.bronze_reader import load_bronze_data
from src.silver.clickstream_silver import transform_clickstream


def main():

    spark, crm, orders, support, clickstream, product = load_bronze_data()

    clickstream = transform_clickstream(clickstream)

    print("=" * 60)
    print("Clickstream Silver Schema")
    print("=" * 60)

    clickstream.printSchema()

    clickstream.show(10, truncate=False)

    spark.stop()


if __name__ == "__main__":
    main()