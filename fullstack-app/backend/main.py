from datetime import datetime, timezone
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Status API", version="1.0.0")


class ServiceStatus(BaseModel):
    service: str
    status: str
    latency_ms: float
    timestamp: str


@app.get("/api/health")
def health_check():
    return {"status": "healthy"}


@app.get("/api/status", response_model=list[ServiceStatus])
def get_system_status():
    now = datetime.now(timezone.utc).isoformat()
    return [
        ServiceStatus(service="API Gateway (Nginx)", status="online", latency_ms=1.2, timestamp=now),
        ServiceStatus(service="Core Backend (FastAPI)", status="online", latency_ms=4.8, timestamp=now),
        ServiceStatus(service="Auth Worker", status="online", latency_ms=12.4, timestamp=now),
    ]
