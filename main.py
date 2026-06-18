from fastapi import FastAPI, Request
from prometheus_fastapi_instrumentator import Instrumentator
from src.exporters.custom_metrics import REQUESTS_BY_ENDPOINT, REQUEST_LATENCY, ACTIVE_CONNECTIONS
import time
import structlog

logger = structlog.get_logger()
app = FastAPI(title="Microservice Observability Demo")

Instrumentator().instrument(app).expose(app)

@app.middleware("http")
async def metrics_middleware(request: Request, call_next):
    ACTIVE_CONNECTIONS.inc()
    start = time.time()
    response = await call_next(request)
    duration = time.time() - start
    REQUESTS_BY_ENDPOINT.labels(
        method=request.method, endpoint=request.url.path, status=response.status_code
    ).inc()
    REQUEST_LATENCY.labels(method=request.method, endpoint=request.url.path).observe(duration)
    ACTIVE_CONNECTIONS.dec()
    return response

@app.get("/")
async def root():
    return {"service": "observability-demo", "status": "running"}

@app.get("/api/orders")
async def get_orders():
    return {"orders": [{"id": 1, "total": 99.99}, {"id": 2, "total": 149.50}]}

@app.get("/health")
async def health():
    return {"status": "healthy", "checks": {"db": "up", "cache": "up"}}
