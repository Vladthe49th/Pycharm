from typing import Protocol, runtime_checkable
import random
import requests


# Protocol
@runtime_checkable
class TemperatureSensor(Protocol):
    def read_temperature(self) -> float:
        ...

    def get_sensor_id(self) -> str:
        ...


# Realisations

class WeatherAPISensor:
    def __init__(self):
        self._id = "WAS26-Odesa"

    def read_temperature(self) -> float:
        try:
            url = "https://api.open-meteo.com/v1/forecast"
            params = {
                "latitude": 46.48,
                "longitude": 30.73,
                "current": "temperature_2m"
            }

            response = requests.get(url, params=params, timeout=5)
            response.raise_for_status()

            data = response.json()
            return float(data["current"]["temperature_2m"])

        except Exception as e:
            raise RuntimeError(f"Couldn`t get data from API: {e}")

    def get_sensor_id(self) -> str:
        return self._id


class SimulatedSensor:
    def __init__(self, base: float, deviation: float):
        self.base = base
        self.deviation = deviation
        self._id = "SIM-001"

    def read_temperature(self) -> float:
        return self.base + random.uniform(-self.deviation, self.deviation)

    def get_sensor_id(self) -> str:
        return self._id


class FakeAlways25:
    def read_temperature(self) -> float:
        return 25.0

    def get_sensor_id(self) -> str:
        return "Fake-25"


class BrokenSensor:
    def read_temperature(self) -> float:
        raise RuntimeError("Sensor is broken!")

    def get_sensor_id(self) -> str:
        return "BROKEN-999"


# Something for isinstance
class RealDHT22:
    def read_temperature(self) -> float:
        return 22.5

    def get_sensor_id(self) -> str:
        return "DHT22-REAL"


# Monitoring function

def monitor_room(sensors: list[TemperatureSensor]) -> None:
    for sensor in sensors:
        try:
            temp = sensor.read_temperature()
            print(f"[{sensor.get_sensor_id()}] Temperature: {temp:.1f} °C")
        except Exception as e:
            print(f"[{sensor.get_sensor_id()}] ERROR: {e}")


# Testing

if __name__ == "__main__":
    sensors: list[TemperatureSensor] = [
        WeatherAPISensor(),
        SimulatedSensor(base=21.5, deviation=3.0),
        FakeAlways25(),
        BrokenSensor()
    ]

    monitor_room(sensors)

    print("\nChecking Protocol:")
    print(isinstance(RealDHT22(), TemperatureSensor))   # True
    print(isinstance({"temp": 22}, TemperatureSensor))  # False