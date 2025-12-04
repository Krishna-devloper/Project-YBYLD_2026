from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import random, datetime, os
import sqlite3

app = FastAPI(title="GeoAIDAR Backend (Prototype)")

DB_PATH = os.environ.get('DATABASE_URL', 'sqlite:///geoaidar.db').replace('sqlite:///', '')

def init_db():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS sensors
                 (id TEXT, timestamp TEXT, water_level REAL, lat REAL, lon REAL)''')
    conn.commit()
    conn.close()

class SensorPayload(BaseModel):
    sensor_id: str
    timestamp: str
    water_level_cm: float
    latitude: float
    longitude: float

@app.on_event("startup")
def startup_event():
    init_db()

@app.get("/health")
def health():
    return {"status":"ok", "time": datetime.datetime.utcnow().isoformat()}

@app.post("/sensor")
def ingest_sensor(payload: SensorPayload):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("INSERT INTO sensors VALUES (?,?,?,?,?)",
              (payload.sensor_id, payload.timestamp, payload.water_level_cm, payload.latitude, payload.longitude))
    conn.commit()
    conn.close()
    level = payload.water_level_cm
    if level > 100:
        status = "ALERT"
    else:
        status = "OK"
    return {"sensor": payload.sensor_id, "status": status}

@app.get("/predict/flood")
def predict_flood(lat: float, lon: float):
    score = round(random.uniform(0,1), 3)
    return {"lat": lat, "lon": lon, "risk_score": score}
