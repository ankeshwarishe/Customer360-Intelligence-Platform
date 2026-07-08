from src.silver.bronze_reader import load_bronze_data
from src.silver.crm_silver import transform_crm


def main():

    spark, crm, orders, support, clickstream, product = load_bronze_data()

    crm = transform_crm(crm)

    print("=" * 60)
    print("CRM Silver Schema")
    print("=" * 60)

    crm.printSchema()

    crm.show(10, truncate=False)

    spark.stop()


if __name__ == "__main__":
    main()