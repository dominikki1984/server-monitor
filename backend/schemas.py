from pydantic import BaseModel, Field
from datetime import datetime

class IngestPayload(BaseModel):
    host: str = Field(..., examples=["server-1"])
    cpu: float
    ram: float
    disk: float
    load1: float

class HostOut(BaseModel):
    id: int
    name: str
    last_seen: datetime

class MetricOut(BaseModel):
    ts: datetime
    cpu: float
    ram: float
    disk: float
    load1: float
