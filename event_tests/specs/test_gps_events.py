from event_tests.data import generate_gps_event
from event_tests.producer import publish_gps_event
from event_tests.consumer import consume_gps_event

def test_gps_event_is_published_and_received():

    gps_event = generate_gps_event()

    publish_gps_event(gps_event)

    received_event = consume_gps_event(
        expected_vehicle_id=gps_event["vehicleId"]
    )

    # El mensaje se recibió
    assert received_event is not None

    # El mensaje tiene la estructura correcta
    assert set(received_event.keys()) == {
        "vehicleId",
        "lat",
        "lng",
        "speed"
    }

    # Los tipos de datos del mensaje son correctos
    assert isinstance(received_event["vehicleId"], str)
    assert isinstance(received_event["lat"], float)
    assert isinstance(received_event["lng"], float)
    assert isinstance(received_event["speed"], int)

    # Los datos recibidos son idénticos a los publicados
    assert received_event == gps_event