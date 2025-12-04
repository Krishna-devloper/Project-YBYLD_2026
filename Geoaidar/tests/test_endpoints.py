# tests/test_endpoints.py
from fastapi.testclient import TestClient
from backend import app
client = TestClient(app)

def test_health():
    r = client.get("/health")
    assert r.status_code == 200
    assert "status" in r.json()

def test_predict():
    r = client.get("/predict/flood?lat=26.449&lon=80.340")
    assert r.status_code == 200
    data = r.json()
    assert "risk_score" in data
    assert 0.0 <= data["risk_score"] <= 1.0

def test_sensor_post():
    payload = {
        "sensor_id":"test-sensor",
        "timestamp":"2025-12-04T12:00:00Z",
        "water_level_cm": 50.0,
        "latitude":26.449,
        "longitude":80.340
    }
    r = client.post("/sensor", json=payload)
    assert r.status_code == 200
    assert "sensor" in r.json()
