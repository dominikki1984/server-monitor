# Server Monitor (Python) — Dashboard + Alerts

System do monitorowania infrastruktury serwerowej:
- agent zbiera metryki (CPU/RAM/Disk/Load)
- backend (FastAPI) zapisuje dane do bazy (PostgreSQL) i udostępnia REST API
- dashboard (Streamlit) wyświetla wykresy w czasie
- (opcjonalnie) alerty/incidenty — wykrywanie przekroczeń progów

## Architektura
**Agent (psutil)** → **FastAPI /ingest** → **PostgreSQL** → **Streamlit dashboard**

## Wymagania
- Docker + Docker Compose
- Python 3.10+ (do uruchomienia agenta lokalnie)

## Uruchomienie (Docker)
W katalogu projektu:

```bash
docker compose up -d --build
Backend (Swagger): http://localhost:8000/docs

Dashboard: http://localhost:8501

Uruchomienie agenta (lokalnie)
Agent działa poza dockerem (na monitorowanym hoście).

bash
Skopiuj kod
cd agent
python3 -m venv .venv
source .venv/bin/activate
pip install psutil requests

export API_URL="http://<IP_SERWERA>:8000"
export INGEST_TOKEN="dev-token"
export INTERVAL=5
# opcjonalnie wymuszenie nazwy hosta:
# export HOSTNAME_OVERRIDE="laptop"

python agent.py
Po chwili host pojawi się na dashboardzie.

API (skrót)
POST /ingest — wysyłanie metryk (wymaga header X-Token)

GET /hosts — lista hostów

GET /metrics/{host_name}?limit=200 — metryki hosta

Przykład POST /ingest
bash
Skopiuj kod
curl -X POST "http://localhost:8000/ingest" \
  -H "X-Token: dev-token" \
  -H "Content-Type: application/json" \
  -d '{"host":"laptop","cpu":10,"ram":20,"disk":30,"load1":0.5}'
Struktura katalogów
backend/ — FastAPI + modele + baza

dashboard/ — Streamlit UI

agent/ — agent zbierający metryki (psutil)

docker-compose.yml — uruchomienie całego stosu

Roadmap / Pomysły na rozwój
alerty (CPU/RAM/DISK) + tabela incydentów

webhook Discord/Slack

wykrywanie host down (brak danych > X sekund)

autoryzacja per-host tokenem
EOF

yaml
Skopiuj kod

---

## 3) Zrób pierwszy commit
Sprawdź co zostanie dodane:

```bash
git status
Dodaj pliki:

bash
Skopiuj kod
git add .
git commit -m "Initial version: agent + FastAPI backend + Streamlit dashboard"
