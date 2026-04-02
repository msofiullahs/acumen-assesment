# Customer Data Pipeline

A data pipeline with 3 Docker services that ingests customer data from a mock API into PostgreSQL.

## Architecture

```
Flask (JSON) → FastAPI (Ingest) → PostgreSQL → API Response
```

| Service | Port | Description |
|---------|------|-------------|
| mock-server | 5000 | Flask API serving customer JSON data |
| pipeline-service | 8000 | FastAPI ingestion pipeline |
| postgres | 5432 | PostgreSQL data storage |

## Prerequisites

- Docker Desktop (running)
- Python 3.10+
- Git

## Quick Start

```bash
# Start all services
docker-compose up -d

# Verify services are running
docker-compose ps
```

## API Endpoints

### Flask Mock Server (port 5000)

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/customers` | GET | Paginated customer list (`page`, `limit` params) |
| `/api/customers/{id}` | GET | Single customer by ID |
| `/api/health` | GET | Health check |

### FastAPI Pipeline (port 8000)

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/ingest` | POST | Fetch from Flask and upsert into PostgreSQL |
| `/api/customers` | GET | Paginated customers from database |
| `/api/customers/{id}` | GET | Single customer from database |
| `/api/health` | GET | Health check |

## Testing

```bash
# Test Flask mock server
curl http://localhost:5000/api/customers?page=1&limit=5

# Ingest data into PostgreSQL
curl -X POST http://localhost:8000/api/ingest

# Query customers from database
curl http://localhost:8000/api/customers?page=1&limit=5

# Get single customer
curl http://localhost:8000/api/customers/CUST001
```

## Project Structure

```
project-root/
├── docker-compose.yml
├── README.md
├── mock-server/
│   ├── app.py
│   ├── data/customers.json
│   ├── Dockerfile
│   └── requirements.txt
└── pipeline-service/
    ├── main.py
    ├── models/customer.py
    ├── services/ingestion.py
    ├── database.py
    ├── Dockerfile
    └── requirements.txt
```
