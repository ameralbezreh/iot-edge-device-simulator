# IoT Edge Device Telemetry Simulator

A Python simulation of an IoT edge device that generates sensor readings and
publishes them as telemetry over MQTT — modelling the kind of connected device
found in parking kiosks, industrial sensors, and other edge deployments.

## Overview

The project simulates a field device that periodically reads a sensor, packages
the reading as JSON, and publishes it to an MQTT broker on a per-device topic.
It demonstrates an end-to-end edge-telemetry pipeline in clean, tested Python:
device modelling, serialization, messaging, logging, and failure-aware testing.

## Features

- **Object-oriented device model** — an `EdgeDevice` class with an immutable
  `Reading` dataclass for telemetry.
- **MQTT telemetry publishing** — JSON payloads sent to `devices/<id>/telemetry`.
- **Structured logging** — timestamped logs that escalate to `WARNING` when a
  reading exceeds a temperature threshold.
- **Realistic sensor simulation** — temperatures drawn from a Gaussian
  distribution, so data clusters around a norm with occasional spikes.
- **Unit tested, broker-free** — the MQTT client is mocked in tests, so the
  suite runs instantly offline, including on CI, with no real broker required.

## How it works

```
read_sensor()  ->  Reading (dataclass)  ->  to_json()  ->  client.publish()
                                                               |
                                                    topic: devices/<id>/telemetry
```

Each cycle, the device produces a `Reading`, serializes it to JSON, and publishes
it. A background MQTT loop handles the network connection; readings above the
threshold are logged as warnings so a fleet operator can spot problems quickly.

## Tech stack

Python 3 · paho-mqtt · pytest · unittest.mock

## Getting started

### Prerequisites
- Python 3.10+

### Installation
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install paho-mqtt pytest
```

### Run
```bash
python3 edge_device.py
```
Publishes five readings to a public test broker, one per second.

### Tests
```bash
pytest -q
```

## Design notes

- **`Reading` is a `@dataclass`, `EdgeDevice` is a plain class.** `Reading` only
  holds data, so a dataclass removes boilerplate; `EdgeDevice` carries setup
  logic and behaviour, so a hand-written constructor is clearer.
- **Tests mock the MQTT client.** This keeps them fast, offline, and
  deterministic, and makes it possible to simulate failure scenarios — such as a
  device going offline mid-publish — that are hard to reproduce with real
  hardware.