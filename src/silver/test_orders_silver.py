from src.silver.bronze_reader import load_bronze_data
from src.silver.orders_silver import transform_orders


def main():

    spark, crm, orders, support, clickstream, product = load_bronze_data()

    orders = transform_orders(orders)

    print("=" * 60)
    print("Orders Silver Schema")
    print("=" * 60)

    orders.printSchema()

    orders.show(10, truncate=False)

    spark.stop()


if __name__ == "__main__":
    main()