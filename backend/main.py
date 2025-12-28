import os
from fastapi import FastAPI, Header, HTTPException, Depends
from sqlalchemy.orm import Session
from sqlalchemy import select, desc
from db import SessionLocal, engine
from models import Host, Metric, Base
from schemas import IngestPayload, HostOut, MetricOut

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Server Monitor")

INGEST_TOKEN = os.environ.get("INGEST_TOKEN", "dev-token")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/ingest")
def ingest(payload: IngestPayload, x_token: str = Header(default=""), db: Session = Depends(get_db)):
    if x_token != INGEST_TOKEN:
        raise HTTPException(status_code=401, detail="Bad token")

    host = db.scalar(select(Host).where(Host.name == payload.host))
    if not host:
        host = Host(name=payload.host)
        db.add(host)
        db.commit()
        db.refresh(host)

    metric = Metric(
        host_id=host.id,
        cpu=payload.cpu,
        ram=payload.ram,
        disk=payload.disk,
        load1=payload.load1,
    )
    db.add(metric)
    db.commit()
    return {"ok": True}

@app.get("/hosts", response_model=list[HostOut])
def list_hosts(db: Session = Depends(get_db)):
    hosts = db.scalars(select(Host).order_by(Host.name)).all()
    return hosts

@app.get("/metrics/{host_name}", response_model=list[MetricOut])
def get_metrics(host_name: str, limit: int = 200, db: Session = Depends(get_db)):
    host = db.scalar(select(Host).where(Host.name == host_name))
    if not host:
        raise HTTPException(status_code=404, detail="Host not found")

    rows = db.scalars(
        select(Metric).where(Metric.host_id == host.id).order_by(desc(Metric.ts)).limit(limit)
    ).all()

    rows.reverse()
    return [{"ts": r.ts, "cpu": r.cpu, "ram": r.ram, "disk": r.disk, "load1": r.load1} for r in rows]
