from functools import lru_cache
from pathlib import Path

import mlflow
import mlflow.pyfunc
import pandas as pd
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from prometheus_fastapi_instrumentator import Instrumentator
from prometheus_client import Counter

BASE_DIR = Path(__file__).resolve().parent.parent
LOCAL_MLRUNS_ROOT = BASE_DIR / "mlruns"

mlflow.set_tracking_uri("http://mlflow-server:5000")

app = FastAPI(title="AQI Prediction API")
Instrumentator().instrument(app).expose(app)

class PredictionInput(BaseModel):
    pm2_5: float
    pm10: float
    co: float
    no2: float
    o3: float
    temperature: float
    humidity: float
    pressure: float
    wind_speed: float
    location: str

prediction_counter = Counter(
    "aqi_prediction_total",
    "Jumlah prediksi per kelas",
    ["prediction"]
)

def _latest_local_model_path() -> Path:
    model_files = list(LOCAL_MLRUNS_ROOT.rglob("MLmodel"))
    if not model_files:
        raise FileNotFoundError("No local MLflow model artifacts found under mlruns/")

    latest_mlmodel = max(model_files, key=lambda path: path.stat().st_mtime)
    return latest_mlmodel.parent


@lru_cache(maxsize=1)
def load_model():
    local_model_path = _latest_local_model_path()
    return mlflow.pyfunc.load_model(str(local_model_path))


@app.get("/")
def root():
    return {"status": "ok"}


@app.post("/predict")
def predict(payload: PredictionInput):
    model = load_model()
    input_frame = pd.DataFrame([payload.model_dump()])

    try:
        prediction = model.predict(input_frame)
        prediction_counter.labels(
            prediction=str(prediction[0])
        ).inc()
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Prediction failed: {exc}") from exc

    return {"prediction": int(prediction[0])}