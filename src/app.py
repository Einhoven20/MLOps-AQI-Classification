from functools import lru_cache
from pathlib import Path

import mlflow
import mlflow.pyfunc
import pandas as pd
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel


BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_URI = "models:/aqi-classifier/5"
LOCAL_MODEL_ROOT = BASE_DIR / "mlruns" / "0" / "models"

mlflow.set_tracking_uri("http://mlflow-server:5000")

app = FastAPI(title="AQI Prediction API")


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


def _latest_local_model_path() -> Path:
    artifact_paths = list(LOCAL_MODEL_ROOT.glob("*/artifacts"))
    if not artifact_paths:
        raise FileNotFoundError("No local MLflow model artifacts found")

    return max(artifact_paths, key=lambda path: path.stat().st_mtime)


@lru_cache(maxsize=1)
def load_model():
    try:
        return mlflow.pyfunc.load_model(MODEL_URI)
    except Exception:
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
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Prediction failed: {exc}") from exc

    return {"prediction": int(prediction[0])}