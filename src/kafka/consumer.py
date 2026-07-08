import json
import warnings

warnings.filterwarnings("ignore", category=DeprecationWarning)
from kafka import KafkaConsumer

from src.kafka.kafka_config import (
    BOOTSTRAP_SERVERS,
    TOPIC_NAME,
    GROUP_ID
)

consumer = KafkaConsumer(
    TOPIC_NAME,
    bootstrap_servers=BOOTSTRAP_SERVERS,
    group_id=GROUP_ID,
    auto_offset_reset="earliest",
    value_deserializer=lambda m: json.loads(m.decode("utf-8"))
)

print("Consumer Started...\n")

count = 0

for message in consumer:

    event = message.value

    print("=" * 70)
    print(f"Source : {event['source']}")
    print(f"Timestamp : {event['timestamp']}")
    print(event["payload"])

    count += 1

    if count == 20:
        break

consumer.close()