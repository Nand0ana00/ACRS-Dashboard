# backend/app/schemas.py

from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class EventCreate(BaseModel):
    # A sample of the fields you might get from a network event
    timestamp: datetime
    src_ip: str
    dst_ip: str
    src_port: int
    dst_port: int
    protocol: str
    # Add other features from your dataset

class DetectionResponse(BaseModel):
    is_threat: bool
    threat_type: Optional[str]
    confidence: float

# You can add more schemas as needed for other API endpoints
