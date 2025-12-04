# GeoAIDAR – AI & GIS Based Disaster Anticipation & Rapid Response System

## Overview
GeoAIDAR is an open-source platform integrating AI, GIS, IoT, and drone analytics
to provide hyperlocal disaster prediction, detection, and rapid response.

This repository is prepared as a submission-ready package for VBYLD-2026 (Theme: AI, GIS & Emerging Technologies).
It contains code scaffolding, documentation, architecture diagrams, sample data, test cases, and instructions to run a minimal prototype locally or via Docker.

---

## Repo Structure
```
geoaidar_complete/
 ├── backend/
 ├── frontend/
 ├── models/
 ├── gis/
 ├── drone-analytics/
 ├── sensors/
 ├── docs/
 │    ├── architecture.md
 │    ├── architecture_diagram.png
 │    ├── design.md
 ├── data/
 ├── tests/
 ├── docker-compose.yml
 ├── .env.example
 ├── LICENSE
 ├── README.md
```

---

## Quick Start (Docker - recommended)
1. Install Docker & Docker Compose.
2. Clone the repo and `cd geoaidar_complete`.
3. Copy `.env.example` to `.env` and edit values if needed.
4. Run:
```bash
docker-compose up --build
```
5. Backend API will be available at `http://localhost:8000`.
6. Open `frontend/index.html` in a browser for the placeholder UI.

---

## Quick Start (Local - Python)
1. Create and activate a virtual environment:
```bash
python3 -m venv venv
source venv/bin/activate
```
2. Install backend dependencies:
```bash
pip install -r backend/requirements.txt
```
3. Set environment variables (or copy `.env.example`):
```bash
export DATABASE_URL=sqlite:///geoaidar.db
export SECRET_KEY=changeme
```
4. Run backend:
```bash
python backend/app.py
```
5. Visit `http://localhost:8000`.

---

## Environment Variables (.env.example)
```
# Sample .env.example
DATABASE_URL=sqlite:///geoaidar.db
SECRET_KEY=change_this_secret
SENSOR_API_KEY=sample_sensor_key
DRONE_STORAGE_PATH=/data/drone_images
```

---

## Docker Compose (services)
- **backend**: FastAPI app
- **frontend**: static placeholder served via simple http server
- **db**: (optional) Postgres (not required for prototype)

---

## Running Tests
This repo includes basic pytest tests under `/tests`.
Run tests:
```bash
pip install pytest
pytest -q
```

---

## Sample Data & Test Cases
See `/data` for sample CSVs (rainfall, sensors) and `/tests` for unit tests that validate API endpoints and simple model outputs.

---

## Technical Design Documents
See `/docs/architecture.md` and `/docs/design.md`. The `/docs/architecture_diagram.png` is a visual diagram of the system.

---

## License
MIT License – see LICENSE file.

---

## Contact
Maintainer: Krishna Gupta
