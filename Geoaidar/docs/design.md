# Design Notes

- Data ingestion is event-driven. MQTT/HTTP bridges for sensors.
- Models are deployed as saved_model format and served via TensorFlow.
- PostGIS for spatial indexing and queries; raster data stored separately.
- Authentication via API keys for devices and OAuth2 for users.
- Alerts sent via SMS/WhatsApp/email through gateway integrations.
