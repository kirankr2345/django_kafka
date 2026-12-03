from kafka import KafkaConsumer
import json


consumer = KafkaConsumer(
    "order_created",
    bootstrap_servers=["kafka:9092"],
    auto_offset_reset="earliest",
    group_id="orders_group",
    value_deserializer=lambda m:json.loads(m.decode("utf-8"))
)


def consume_messages():

    print("Listening...")

    for msg in consumer:

        data = msg.value

        print("Received")
        print(data)