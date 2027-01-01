"""A small, production-minded model API.

    fastapi dev app.py      then open http://127.0.0.1:8000/docs
"""

import json
import logging
import time
import uuid
from pathlib import Path

from fastapi import FastAPI, Request
from pydantic import BaseModel, ConfigDict, Field

logging.basicConfig(level=logging.INFO, format="%(message)s")
log = logging.getLogger("delivery")

# Load once at start-up. Loading on every request is a classic slow mistake.
MODEL = json.loads((Path(__file__).resolve().parent / "model.json").read_text(encoding="utf-8"))
app = FastAPI(title="Delivery time API", version=MODEL["version"])


class Delivery(BaseModel):
    """The input. Limits match the training data: outside it, we would be guessing."""

    model_config = ConfigDict(extra="forbid")  # a misspelt field is an error

    distance_km: float = Field(gt=0, le=15)
    items: int = Field(ge=1, le=10)
    is_raining: bool


class Prediction(BaseModel):
    minutes: float
    model_version: str


@app.middleware("http")
async def log_requests(request: Request, call_next):
    """One JSON log line per request, so a tool can search and count them."""
    start, request_id = time.perf_counter(), uuid.uuid4().hex[:8]
    response = await call_next(request)
    log.info(json.dumps({
        "request_id": request_id,
        "path": request.url.path,
        "status": response.status_code,
        "ms": round((time.perf_counter() - start) * 1000, 1),
    }))
    response.headers["X-Request-ID"] = request_id
    return response


@app.get("/health")
def health():
    """For the hosting platform: is this service alive, and which model is it?"""
    return {"status": "ok", "model_version": MODEL["version"]}


@app.post("/predict")
def predict(delivery: Delivery) -> Prediction:
    values = delivery.model_dump()
    # Read features by name, in the order used for training.
    minutes = MODEL["bias"] + sum(w * values[f] for w, f in zip(MODEL["weights"], MODEL["features"]))
    return Prediction(minutes=round(minutes, 1), model_version=MODEL["version"])
