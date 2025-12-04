import requests
URL = "http://localhost:8000/sensor"
sample = {
    "sensor_id":"esp32-002",
    "timestamp":"2025-12-04T12:05:00Z",
    "water_level_cm": 120.0,
    "latitude":26.450,
    "longitude":80.341
}
r = requests.post(URL, json=sample)
print(r.status_code, r.text)
