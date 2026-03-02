# Viability-Aware Organ Transplant Allocation & Logistics System

A production-grade backend built with FastAPI, PostgreSQL, SQLAlchemy (async), Alembic, and Pydantic v2.

---

## Prerequisites

- Python 3.11+
- PostgreSQL 14+
- pip

---

## Setup

### 1. Clone and install dependencies

```bash
cd organ_system
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Configure environment

```bash
cp .env.example .env
# Edit .env with your PostgreSQL credentials
```

`.env` example:
```
DATABASE_URL=postgresql+asyncpg://postgres:password@localhost:5432/organ_db
SECRET_KEY=supersecretkey
LOG_LEVEL=INFO
VIABILITY_K_CONSTANT=0.05
RISK_SCORE_THRESHOLD=0.75
```

### 3. Create the PostgreSQL database

```bash
psql -U postgres -c "CREATE DATABASE organ_db;"
```

### 4. Run Alembic migrations

```bash
alembic revision --autogenerate -m "initial"
alembic upgrade head
```

### 5. Start the server

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

API docs available at: http://localhost:8000/docs

---

## API Curl Examples

### Create a Donor
```bash
curl -X POST http://localhost:8000/donors/ \
  -H "Content-Type: application/json" \
  -d '{"name": "John Smith", "blood_group": "O+", "age": 42}'
```

### Create a Recipient
```bash
curl -X POST http://localhost:8000/recipients/ \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Alice Johnson",
    "blood_group": "O+",
    "urgency_level": 5,
    "waiting_time_days": 120.0,
    "distance_km": 50.0
  }'
```

### Register an Organ
```bash
curl -X POST http://localhost:8000/organs/ \
  -H "Content-Type: application/json" \
  -d '{
    "donor_id": "<DONOR_UUID>",
    "organ_type": "kidney",
    "blood_group": "O+",
    "retrieval_timestamp": "2024-06-01T10:00:00",
    "max_viability_hours": 24.0
  }'
```

### Register a Hospital
```bash
curl -X POST http://localhost:8000/hospitals/ \
  -H "Content-Type: application/json" \
  -d '{
    "name": "City General Hospital",
    "location": "New York, NY",
    "icu_beds_available": 8,
    "readiness_score": 92.0
  }'
```

### Start a Transport Event
```bash
curl -X POST http://localhost:8000/transport/start \
  -H "Content-Type: application/json" \
  -d '{
    "organ_id": "<ORGAN_UUID>",
    "start_time": "2024-06-01T10:30:00",
    "estimated_arrival": "2024-06-01T12:30:00"
  }'
```

### Update Transport (mark actual arrival)
```bash
curl -X POST http://localhost:8000/transport/update \
  -H "Content-Type: application/json" \
  -d '{
    "transport_event_id": "<TRANSPORT_UUID>",
    "actual_arrival": "2024-06-01T12:45:00",
    "delay_flag": true
  }'
```

### Run Allocation for an Organ
```bash
curl -X POST http://localhost:8000/allocate/<ORGAN_UUID>
```

### Get Allocations for an Organ
```bash
curl http://localhost:8000/allocations/<ORGAN_UUID>
```

### Get Audit Logs for an Allocation
```bash
curl http://localhost:8000/audit/<ALLOCATION_UUID>
```

---

## Engine Summary

| Engine | Purpose |
|---|---|
| Matching Engine | Blood-group compatibility + priority scoring |
| Viability Engine | Survival probability via exponential decay |
| Logistics Engine | Transport time estimation with delay penalty |
| Risk Engine | Composite risk from transport ratio + readiness |
| Fraud Engine | Deviation scoring + SHA-256 hash chain audit |
| Reallocation Engine | Auto re-ranks if risk exceeds threshold |
