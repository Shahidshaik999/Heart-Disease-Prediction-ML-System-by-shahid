# backend/api.py

from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
import joblib
import numpy as np
import pandas as pd   # ⬅️ add this
import json
from pathlib import Path


app = FastAPI()

# ---------- CORS: allow frontend to call this API ----------
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",  # Vite dev server
        "*",                      # (keep * only for local/testing)
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

BASE_DIR = Path(__file__).parent

# ---------- Load model and metrics ----------
model = joblib.load(BASE_DIR / "model.joblib")

with open(BASE_DIR / "metrics.json") as f:
    METRICS = json.load(f)


# ---------- Request body for /predict ----------
class Patient(BaseModel):
    # these names and order match your CSV columns
    age: float
    sex: int
    cp: int
    trestbps: float
    chol: float
    fbs: int
    restecg: int
    thalach: float
    exang: int
    oldpeak: float
    slope: int
    ca: int
    thal: int


def risk_bucket(prob: float) -> str:
    if prob < 0.3:
        return "Low"
    elif prob < 0.7:
        return "Moderate"
    else:
        return "High"


# ---------- API routes ----------

@app.post("/predict")
def predict_heart_risk(patient: Patient):
    # Convert incoming data to a pandas DataFrame with column names
    # This must match the columns used during training (age, sex, cp, ...)
    data = patient.dict()
    X = pd.DataFrame([data])  # 1-row dataframe with correct column names

    prob = float(model.predict_proba(X)[0][1])  # probability of class 1
    label = int(prob >= 0.5)

    return {
      "probability": prob,
      "risk_level": risk_bucket(prob),
      "has_disease": bool(label),
    }


@app.get("/metrics")
def get_metrics():
    # send metrics for Model Comparison page
    return METRICS
