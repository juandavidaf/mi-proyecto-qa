import uuid

def generate_gps_event():
    return {
        "vehicleId": f"VEH-{uuid.uuid4().hex[:8].upper()}",
        "lat": 4.60,
        "lng": -74.08,
        "speed": 65
    }