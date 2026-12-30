from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
import random
from datetime import datetime, timedelta

app = FastAPI(title="SkyWatch API", version="1.0.0")

@app.middleware("http")
async def mark_demo(request, call_next):
    response = await call_next(request)
    response.headers["X-Vitharn-Demo"] = "synthetic"
    return response


app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://127.0.0.1:5173", "http://localhost:5173", "http://127.0.0.1:4173", "http://localhost:4173"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

class WildfireDetection(BaseModel):
    id: int
    location: str
    severity: str
    confidence: float
    area: float
    detected_at: str
    coordinates: dict

class SatelliteStatus(BaseModel):
    active: bool
    coverage: float
    last_scan: str
    next_scan: str
    satellite_id: str

class Alert(BaseModel):
    id: int
    type: str
    message: str
    severity: str
    timestamp: str

@app.get("/")
async def root():
    return {"message": "SkyWatch API - Satellite Wildfire Detection (synthetic demo)", "version": "1.0.0"}

@app.get("/health")
async def health():
    return {"status": "healthy"}

@app.get("/api/detections", response_model=List[WildfireDetection])
async def get_detections():
    detections = [
        {"id": 1, "location": "California North", "severity": "high", "confidence": 92, "area": 450, "detected_at": "2024-01-15T14:30:00", "coordinates": {"lat": 39.5, "lng": -121.5}},
        {"id": 2, "location": "Oregon Coast", "severity": "medium", "confidence": 78, "area": 120, "detected_at": "2024-01-15T12:15:00", "coordinates": {"lat": 43.5, "lng": -124.5}},
        {"id": 3, "location": "Washington East", "severity": "low", "confidence": 65, "area": 45, "detected_at": "2024-01-15T10:00:00", "coordinates": {"lat": 47.5, "lng": -119.5}},
    ]
    return detections

@app.get("/api/detections/{detection_id}", response_model=WildfireDetection)
async def get_detection(detection_id: int):
    detections = await get_detections()
    for detection in detections:
        if detection["id"] == detection_id:
            return detection
    raise HTTPException(status_code=404, detail="Detection not found")

@app.get("/api/satellite-status", response_model=SatelliteStatus)
async def get_satellite_status():
    return SatelliteStatus(
        active=True,
        coverage=random.uniform(80, 95),
        last_scan=datetime.now().isoformat(),
        next_scan=(datetime.now() + timedelta(minutes=10)).isoformat(),
        satellite_id="SAT-2024-001"
    )

@app.get("/api/alerts", response_model=List[Alert])
async def get_alerts():
    alerts = []
    alert_types = ["New Fire Detected", "Fire Spread Warning", "Containment Update", "Weather Alert"]
    
    for i in range(random.randint(0, 5)):
        alerts.append(Alert(
            id=i,
            type=random.choice(alert_types),
            message=f"Alert for region {random.randint(1, 10)}",
            severity=random.choice(["high", "medium", "low"]),
            timestamp=datetime.now().isoformat()
        ))
    
    return alerts

@app.get("/api/statistics")
async def get_statistics():
    return {
        "total_detections": random.randint(10, 50),
        "active_fires": random.randint(3, 15),
        "total_area": random.randint(1000, 10000),
        "avg_confidence": random.uniform(70, 95),
        "regions_monitored": 25
    }

@app.post("/api/detections/{detection_id}/acknowledge")
async def acknowledge_detection(detection_id: int):
    await get_detection(detection_id)
    return {
        "message": "Demo acknowledgement only; not persisted",
        "detection_id": detection_id,
        "acknowledged_at": datetime.now().isoformat()
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
