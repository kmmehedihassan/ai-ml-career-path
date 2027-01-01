# A model behind an API

A small delivery-time model served with FastAPI, with validation, logs, tests and a Docker image. Read [Lesson 12](../../lessons/12-shipping.md) first.

## Run it

```bash
cd examples/model_api
pip install -r requirements.txt
fastapi dev app.py
```

Open <http://127.0.0.1:8000/docs> and try `/predict` in the browser. Or, in another terminal:

```bash
curl -X POST http://127.0.0.1:8000/predict \
  -H "Content-Type: application/json" \
  -d '{"distance_km": 5, "items": 2, "is_raining": false}'
```

## Run it with Docker

```bash
docker build -t delivery-api .
docker run --rm -p 8000:8000 delivery-api
```

## Test it

```bash
pip install pytest
pytest
```

## The decisions worth copying

| Decision | Why |
| --- | --- |
| The model is JSON, not pickle | Loading a pickle can run hidden code, and it can break between versions |
| The model loads once, at start-up | Loading on each request is slow |
| Limits match the training data | For 500 km the model would only be guessing, so the API refuses |
| Unknown fields are refused | `distnce_km` should be an error, not silently ignored |
| The model version is in each response | When a prediction looks wrong, you know which model made it |
| One JSON log line per request | Tools can search and count it |
| Logs leave out the request body | It may contain private data |
| `/health` exists | The hosting platform can restart a dead service |
| The container doesn't run as root | A break-in does less damage |

## What is missing on purpose

A public service also needs authentication, rate limits, HTTPS and alerts. Adding them is good practice, and a good thing to discuss in an interview.

## Try this

1. Send bad input on purpose and read the 422 response.
2. Add `POST /predict/batch` for up to 100 deliveries, with tests.
3. Add a `/metrics` endpoint that returns the request count and the median response time.
4. Retrain with `python train_model.py`, raise the version, and explain how you would release it safely.
