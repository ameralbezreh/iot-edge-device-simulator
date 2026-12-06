from __future__ import annotations
import json
import time
import random 
from dataclasses import dataclass, asdict 
import paho.mqtt.client as mqtt
import logging 

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s", 
)
log = logging.getLogger(__name__)

@dataclass
class Reading:
    device_id: str
    temperature_c: float
    online: bool

    def to_json(self) -> str:
        return json.dumps(asdict(self))

class EdgeDevice:

    def __init__(self, device_id: str, broker: str= "test.mosquitto.org", port: int= 1883) -> None:
        self.device_id = device_id
        self.broker = broker
        self.port = port
        self.client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)

    def read_sensor(self) -> Reading:
        temp = round(random.gauss(24.0, 3.0), 1)
        return Reading(device_id = self.device_id, temperature_c = temp, online = True)

    def connect(self) -> None:
        self.client.connect(self.broker, self.port, keepalive=60)
        log.info("%s connected to %s", self.device_id, self.broker)

    def publish_reading(self, reading: Reading) -> None:
        topic = f"Devices/{self.device_id}/Telemetry"
        self.client.publish(topic , reading.to_json())
        level = logging.WARNING if reading.temperature_c > 30.0 else logging.INFO 
        log.log(level, "%s published %s", self.device_id, reading.to_json())        

def main() -> None:
    device = EdgeDevice("kiosk-1")
    device.connect()
    device.client.loop_start()
    for _ in range(5):
        reading = device.read_sensor()
        device.publish_reading(reading)
        time.sleep(1)
    device.client.loop_stop()
    device.client.disconnect()
    log.info("%s done", device.device_id)

if __name__ == "__main__":
    main()        
