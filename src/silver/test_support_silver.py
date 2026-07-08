from src.silver.bronze_reader import load_bronze_data
from src.silver.support_silver import transform_support


def main():

    spark, crm, orders, support, clickstream, product = load_bronze_data()

    support = transform_support(support)

    print("=" * 60)
    print("Support Silver Schema")
    print("=" * 60)

    support.printSchema()

    support.show(10, truncate=False)

    spark.stop()


if __name__ == "__main__":
    main()