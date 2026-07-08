from src.spark.spark_session import create_spark_session

spark = create_spark_session()

stream_df = (
    spark.readStream
    .format("kafka")
    .option("kafka.bootstrap.servers", "localhost:9092")
    .option("subscribe", "customer360-events")
    .option("startingOffsets", "earliest")
    .load()
)

events = stream_df.selectExpr(
    "CAST(value AS STRING) AS event_json"
)

query = (
    events.writeStream
    .format("console")
    .outputMode("append")
    .option("truncate", False)
    .start()
)

query.awaitTermination()