from threading import Lock

from kafka import KafkaProducer
from kafka.serializer import JsonSerializer


_producer: KafkaProducer | None = None
_producer_lock = Lock()


def _get_producer() -> KafkaProducer:
    global _producer
    with _producer_lock:
        if _producer is None:
            _producer = KafkaProducer(
                bootstrap_servers=["kafka:9092"],
                value_serializer=JsonSerializer(),
            )
        return _producer


def send_order_created_event(data):
    producer = _get_producer()
    producer.send("order_created", value=data)
    producer.flush()