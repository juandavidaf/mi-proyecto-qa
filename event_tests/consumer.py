import json
import time

from kafka import KafkaConsumer
from kafka.serializer import Deserializer

from event_tests import config


class JsonDeserializer(Deserializer):
    def deserialize(self, topic, headers, data):
        if data is None:
            return None

        return json.loads(data.decode("utf-8"))


def consume_gps_event(expected_vehicle_id=None, timeout_seconds=10):
    consumer = KafkaConsumer(
        config.GPS_TOPIC,
        bootstrap_servers=config.KAFKA_BOOTSTRAP_SERVERS,
        group_id=config.CONSUMER_GROUP_ID,
        auto_offset_reset="earliest",
        enable_auto_commit=False,
        value_deserializer=JsonDeserializer()
    )

    try:
        deadline = time.monotonic() + timeout_seconds

        while time.monotonic() < deadline:
            remaining_ms = max(
                1,
                int((deadline - time.monotonic()) * 1000)
            )
            records = consumer.poll(timeout_ms=remaining_ms)

            for messages in records.values():
                for message in messages:
                    received_event = message.value

                    if expected_vehicle_id is None:
                        return received_event

                    if received_event.get("vehicleId") == expected_vehicle_id:
                        return received_event

        return None

    finally:
        consumer.close()

if __name__ == "__main__":
    event = consume_gps_event()

    if event is not None:
        print("Received event:", event)
    else:
        print("No message received")