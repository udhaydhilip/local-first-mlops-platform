from fastapi import FastAPI
from prometheus_client import Counter, generate_latest
from starlette.responses import Response

app = FastAPI(title="Local MLOps Demo API")

prediction_counter = Counter(
    "prediction_requests_total",
    "Total number of prediction requests"
)

@app.get("/")
def home():
    return {
        "message": "Local-first MLOps project is running",
        "status": "success"
    }

@app.get("/predict")
def predict(value: float = 10):
    prediction_counter.inc()
    result = value * 2
    return {
        "input": value,
        "prediction": result
    }

@app.get("/metrics")
def metrics():
    return Response(generate_latest(), media_type="text/plain")
