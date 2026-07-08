from src.spark.spark_session import create_spark_session


def main():

    spark = create_spark_session()

    print("=" * 60)
    print("Spark Session Created Successfully!")
    print("=" * 60)

    print(f"Spark Version : {spark.version}")

    print(f"Application Name : {spark.sparkContext.appName}")

    spark.stop()


if __name__ == "__main__":
    main()