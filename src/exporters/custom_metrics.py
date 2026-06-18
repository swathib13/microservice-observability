from prometheus_client import Counter, Histogram, Gauge, Info

# Business metrics
REQUESTS_BY_ENDPOINT = Counter(
    "http_requests_by_endpoint_total",
    "Total HTTP requests by endpoint and method",
    ["method", "endpoint", "status"]
)

REQUEST_LATENCY = Histogram(
    "http_request_duration_seconds",
    "Request latency in seconds",
    ["method", "endpoint"],
    buckets=[0.01, 0.025, 0.05, 0.1, 0.25, 0.5, 1.0, 2.5, 5.0]
)

ACTIVE_CONNECTIONS = Gauge(
    "active_connections",
    "Number of active connections"
)

DB_QUERY_DURATION = Histogram(
    "db_query_duration_seconds",
    "Database query execution time",
    ["query_type", "table"],
    buckets=[0.001, 0.005, 0.01, 0.05, 0.1, 0.5, 1.0]
)

APP_INFO = Info("app", "Application metadata")
APP_INFO.info({"version": "1.0.0", "environment": "production"})
