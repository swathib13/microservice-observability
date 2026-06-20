# Microservice Observability

Production-grade observability stack for microservices: custom Prometheus metrics, Grafana dashboards, and structured logging — all running locally with Docker Compose.

## Features

- **Custom Prometheus Metrics** — request count, latency histograms, active connections, DB query duration
- **Grafana Dashboards** — pre-configured datasource with provisioned dashboards
- **FastAPI Instrumentation** — automatic RED metrics (Rate, Errors, Duration)
- **Structured Logging** — JSON logs with `structlog` for correlation
- **Docker Compose** — one-command setup: app + Prometheus + Grafana

## Metrics Exposed

| Metric | Type | Labels |
|--------|------|--------|
| `http_requests_by_endpoint_total` | Counter | method, endpoint, status |
| `http_request_duration_seconds` | Histogram | method, endpoint |
| `active_connections` | Gauge | — |
| `db_query_duration_seconds` | Histogram | query_type, table |

## Quick Start

```bash
docker compose up -d
# App:        http://localhost:8000
# Prometheus: http://localhost:9090
# Grafana:    http://localhost:3000 (admin/admin)
```

## Tech Stack

- Python 3.11+, FastAPI, prometheus-client
- Prometheus, Grafana, Docker Compose
