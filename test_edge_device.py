import json 
from edge_device import Reading, EdgeDevice
from unittest.mock import MagicMock

def test_reading_to_json():
    r = Reading(device_id = "kiosk-1", temperature_c = 24.5, online = True)
    data = json.loads(r.to_json())
    assert data == {'device_id' : 'kiosk-1', 'temperature_c' : 24.5, 'online' : True}

def test_read_sensor_structure():
    device = EdgeDevice("kiosk-1")
    t = device.read_sensor()
    assert t.device_id == "kiosk-1"
    assert t.online is True
    assert isinstance(t.temperature_c, float)

def test_publish_sends_correct_topic_and_payload():
    device = EdgeDevice("kiosk-1")
    device.client = MagicMock()
    reading = Reading("kiosk-1", 24.8, True)
    device.publish_reading(reading)
    device.client.publish.assert_called_once_with(
        "Devices/kiosk-1/Telemetry", reading.to_json()
    )