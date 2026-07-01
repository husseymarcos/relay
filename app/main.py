import json
import logging
import os
import time
import uuid

from fastapi import FastAPI, Request, Response


class JsonFormatter(logging.Formatter):
    def format(self, record):
        data = {"level": record.levelname, "message": record.getMessage(), "service": "relay"}
        for key in ("request_id", "path", "duration_ms"):
            value = getattr(record, key, None)
            if value is not None:
                data[key] = value
        return json.dumps(data)


handler = logging.StreamHandler()
handler.setFormatter(JsonFormatter())
logging.basicConfig(level=os.getenv("LOG_LEVEL", "INFO"), handlers=[handler], force=True)
logger = logging.getLogger("relay")

app = FastAPI(title="Relay", version="0.1.0")


@app.middleware("http")
async def request_id_middleware(request: Request, call_next):
    request_id = request.headers.get("x-request-id", str(uuid.uuid4()))
    start = time.perf_counter()
    response = await call_next(request)
    response.headers["x-request-id"] = request_id
    logger.info(
        "request complete",
        extra={"request_id": request_id, "path": request.url.path, "duration_ms": round((time.perf_counter() - start) * 1000, 2)},
    )
    return response


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/ready")
def ready():
    return {"status": "ready", "database_url_configured": bool(os.getenv("DATABASE_URL"))}


@app.get("/metrics")
def metrics():
    return Response('relay_up 1\n', media_type="text/plain")
