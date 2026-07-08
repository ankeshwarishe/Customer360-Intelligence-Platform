from src.silver.bronze_reader import load_bronze_data
from src.silver.product_silver import transform_product


def main():

    spark, crm, orders, support, clickstream, product = load_bronze_data()

    product = transform_product(product)

    print("=" * 60)
    print("Product Silver Schema")
    print("=" * 60)

    product.printSchema()

    product.show(10, truncate=False)

    spark.stop()


if __name__ == "__main__":
    main()