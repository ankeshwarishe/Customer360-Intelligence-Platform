from kafka.admin import KafkaAdminClient, NewTopic
from kafka.errors import TopicAlreadyExistsError

from src.kafka.kafka_config import (
    BOOTSTRAP_SERVERS,
    TOPIC_NAME,
)

admin = KafkaAdminClient(
    bootstrap_servers=BOOTSTRAP_SERVERS,
    client_id="customer360-admin"
)

topic = NewTopic(
    name=TOPIC_NAME,
    num_partitions=3,
    replication_factor=1
)

try:
    admin.create_topics([topic])
    print(f"Topic '{TOPIC_NAME}' created successfully.")
except TopicAlreadyExistsError:
    print(f"Topic '{TOPIC_NAME}' already exists.")

admin.close()