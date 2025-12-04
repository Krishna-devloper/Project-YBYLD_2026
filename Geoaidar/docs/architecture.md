# Architecture Overview

See architecture_diagram.png for the visual layout.

Components:
- Satellite & Weather Data: External APIs / GEE
- AI Prediction Engine: ML models for flood/heatwave risk scoring
- GIS Engine: PostGIS + Mapbox/Leaflet for spatial visualization
- IoT Sensors: Edge devices (ESP32) that push telemetry
- Drone Analytics: Worker nodes running detection on imagery
- Backend API: FastAPI microservice serving endpoints and ingesting data
- Frontend: Web dashboard (React) and mobile client (Flutter)
