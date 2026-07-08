import json
import time
from pathlib import Path

import pandas as pd
from kafka import KafkaProducer

from src.kafka.kafka_config import BOOTSTRAP_SERVERS, TOPIC_NAME


producer = KafkaProducer(
    bootstrap_servers=BOOTSTRAP_SERVERS,
    value_serializer=lambda v: json.dumps(v, default=str).encode("utf-8")
)


BASE_DIR = Path(__file__).resolve().parents[2]

BRONZE_PATH = BASE_DIR / "data" / "bronze"


FILES = {
    "crm": "crm_clean.parquet",
    "orders": "orders_clean.parquet",
    "support": "support_clean.parquet",
    "clickstream": "clickstream_clean.parquet",
    "product": "product_clean.parquet"
}


def publish_dataset(source, filename):

    file_path = BRONZE_PATH / filename

    df = pd.read_parquet(file_path)

    print(f"\nPublishing {source} ({len(df)} records)...")

    for _, row in df.iterrows():

        event = {
            "source": source,
            "timestamp": pd.Timestamp.now().isoformat(),
            "payload": row.to_dict()
        }

        producer.send(TOPIC_NAME, value=event)

    producer.flush()

    print(f"{source} completed.")


if __name__ == "__main__":

    for source, filename in FILES.items():
        publish_dataset(source, filename)

    producer.close()

    print("\nAll datasets published successfully.")