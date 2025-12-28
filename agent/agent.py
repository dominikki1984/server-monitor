import os
import time
import socket
import psutil
import requests

API_URL = os.environ.get("API_URL", "http://localhost:8000")
TOKEN = os.environ.get("INGEST_TOKEN", "dev-token")
HOSTNAME = os.environ.get("HOSTNAME_OVERRIDE", socket.gethostname())
INTERVAL = int(os.environ.get("INTERVAL", "5"))

def collect():
    cpu = psutil.cpu_percent(interval=0.2)
    ram = psutil.virtual_memory().percent
    disk = psutil.disk_usage("/").percent
    load1 = os.getloadavg()[0] if hasattr(os, "getloadavg") else 0.0
    return {"host": HOSTNAME, "cpu": cpu, "ram": ram, "disk": disk, "load1": float(load1)}

def main():
    while True:
        payload = collect()
        try:
            r = requests.post(
                f"{API_URL}/ingest",
                json=payload,
                headers={"X-Token": TOKEN},
                timeout=5,
            )
            print("sent", payload, "status", r.status_code)
        except Exception as e:
            print("error", e)
        time.sleep(INTERVAL)

if __name__ == "__main__":
    main()
