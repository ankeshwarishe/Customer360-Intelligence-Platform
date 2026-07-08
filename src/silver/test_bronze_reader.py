from src.silver.bronze_reader import load_bronze_data


def main():

    spark, crm, orders, support, clickstream, product = load_bronze_data()

    print("=" * 60)
    print("Bronze Layer Loaded Successfully")
    print("=" * 60)

    print("\nCRM")
    crm.printSchema()
    print("Rows :", crm.count())

    print("\nOrders")
    orders.printSchema()
    print("Rows :", orders.count())

    print("\nSupport")
    support.printSchema()
    print("Rows :", support.count())

    print("\nClickstream")
    clickstream.printSchema()
    print("Rows :", clickstream.count())

    print("\nProduct")
    product.printSchema()
    print("Rows :", product.count())

    spark.stop()


if __name__ == "__main__":
    main()