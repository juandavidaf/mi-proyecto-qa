import json
from kafka import KafkaProducer
from kafka.serializer import Serializer

from event_tests import config

class JsonSerializer(Serializer):
    def serialize(self, topic, headers, data):
        return json.dumps(data).encode("utf-8")

def publish_gps_event(event):
    producer = KafkaProducer(
        bootstrap_servers=config.KAFKA_BOOTSTRAP_SERVERS,
        value_serializer=JsonSerializer()
    )

    try:
        future = producer.send(config.GPS_TOPIC, value=event)
        record_metadata = future.get(timeout=10)

        return record_metadata
    finally:
        producer.close()

if __name__ == "__main__":
    from event_tests.data import generate_gps_event

    gps_event = generate_gps_event()
    metadata = publish_gps_event(gps_event)

    print(f"Topic: {metadata.topic}")
    print(f"Partition: {metadata.partition}")
    print(f"Offset: {metadata.offset}")
